"""Tests of chunk.py and merge.py: a Spanish document split into chunks and
merged again is byte-identical to the original."""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))

import chunk  # noqa: E402
import merge  # noqa: E402

PARAGRAPH = ('El servicio de facturación electrónica recibe cada factura del proveedor, '
             'comprueba la firma y la registra en el libro de entradas. Si la firma no es válida, '
             'el servicio rechaza la factura y avisa al proveedor por correo. ¿Qué ocurre con una '
             'factura duplicada? El servicio la marca como duplicada y no la registra otra vez.\n')


def build_document():
    parts = ['# Manual de facturación electrónica\n', '\n', '**Versión:** 1.4\n', '\n']
    for s in range(1, 7):
        parts += ['## Sección %d. Recepción de facturas del lote %d\n' % (s, s), '\n']
        for p in range(3):
            parts += [PARAGRAPH, '\n']
        parts += ['| Campo | Uso |\n', '|---|---|\n', '| `nif` | Identificador fiscal del emisor |\n', '\n']
        parts += ['```\nfactura validar --lote %d\n```\n' % s, '\n']
    parts[-1:] = []          # one newline at the end of the file
    return ''.join(parts)


class ChunkMerge(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='pts-chunk-')
        self.src = os.path.join(self.tmp, 'src')
        os.makedirs(os.path.join(self.src, 'guias'))
        self.text = build_document()
        with open(os.path.join(self.src, 'guias', 'facturacion.md'), 'w', encoding='utf-8', newline='') as f:
            f.write(self.text)
        self.saved = (chunk.MAX_SINGLE, chunk.LIMIT, chunk.MIN_SOFT)

    def tearDown(self):
        chunk.MAX_SINGLE, chunk.LIMIT, chunk.MIN_SOFT = self.saved
        shutil.rmtree(self.tmp)

    def quiet(self, fn, argv):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return fn(argv)

    def test_round_trip_is_byte_identical(self):
        chunks = os.path.join(self.tmp, 'chunks')
        code = self.quiet(chunk.main, [self.src, '--to', chunks, '--max-single', '300', '--limit', '250',
                                       '--min-soft', '50'])
        self.assertEqual(code, 0)
        parts = sorted(os.listdir(os.path.join(chunks, 'guias__facturacion')))
        self.assertGreater(len(parts), 2)
        # every chunk starts at a heading
        for name in parts[1:]:
            with open(os.path.join(chunks, 'guias__facturacion', name), encoding='utf-8') as f:
                self.assertTrue(f.readline().startswith('## Sección '), name)
        merged = os.path.join(self.tmp, 'merged')
        code = self.quiet(merge.main, ['--manifest', os.path.join(chunks, 'manifest.tsv'),
                                       '--parts', chunks, '--to', merged])
        self.assertEqual(code, 0)
        with open(os.path.join(self.src, 'guias', 'facturacion.md'), 'rb') as f:
            original = f.read()
        with open(os.path.join(merged, 'guias', 'facturacion.md'), 'rb') as f:
            self.assertEqual(f.read(), original)
        self.assertEqual(self.quiet(merge.main, ['--self-test', '--manifest', os.path.join(chunks, 'manifest.tsv'),
                                                 '--src', self.src]), 0)

    def round_trip(self, text):
        """Write text as the source, chunk, merge; return (merged bytes, self-test code, output)."""
        path = os.path.join(self.src, 'guias', 'facturacion.md')
        with open(path, 'wb') as f:
            f.write(text.encode('utf-8'))
        chunks = os.path.join(self.tmp, 'chunks')
        merged = os.path.join(self.tmp, 'merged')
        self.assertEqual(self.quiet(chunk.main, [self.src, '--to', chunks, '--max-single', '300', '--limit', '250',
                                                 '--min-soft', '50']), 0)
        self.assertGreater(len(os.listdir(os.path.join(chunks, 'guias__facturacion'))), 2)
        self.assertEqual(self.quiet(merge.main, ['--manifest', os.path.join(chunks, 'manifest.tsv'),
                                                 '--parts', chunks, '--to', merged]), 0)
        with open(os.path.join(merged, 'guias', 'facturacion.md'), 'rb') as f:
            out = f.read()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = merge.main(['--self-test', '--manifest', os.path.join(chunks, 'manifest.tsv'), '--src', self.src])
        return out, code, buf.getvalue()

    def test_crlf_round_trip_is_byte_identical(self):
        text = self.text.replace('\n', '\r\n')
        out, code, report = self.round_trip(text)
        self.assertEqual(out, text.encode('utf-8'))
        self.assertEqual(code, 0, report)
        self.assertIn('ok (byte-identical)', report)

    def test_no_final_newline_round_trip_is_byte_identical(self):
        text = self.text.rstrip('\n')
        out, code, report = self.round_trip(text)
        self.assertEqual(out, text.encode('utf-8'))
        self.assertIn('ok (byte-identical)', report)

    def test_crlf_one_chunk_document(self):
        text = '# Guía\r\n\r\nEl nodo arranca.\r\n'
        path = os.path.join(self.src, 'guias', 'facturacion.md')
        with open(path, 'wb') as f:
            f.write(text.encode('utf-8'))
        chunks, merged = os.path.join(self.tmp, 'chunks'), os.path.join(self.tmp, 'merged')
        self.assertEqual(self.quiet(chunk.main, [self.src, '--to', chunks]), 0)
        self.assertEqual(self.quiet(merge.main, ['--manifest', os.path.join(chunks, 'manifest.tsv'),
                                                 '--parts', chunks, '--to', merged]), 0)
        with open(os.path.join(merged, 'guias', 'facturacion.md'), 'rb') as f:
            self.assertEqual(f.read(), text.encode('utf-8'))

    def test_self_test_reports_a_change_of_line_ending(self):
        # the source is changed to LF after chunking: the merged CRLF file differs
        text = self.text.replace('\n', '\r\n')
        path = os.path.join(self.src, 'guias', 'facturacion.md')
        with open(path, 'wb') as f:
            f.write(text.encode('utf-8'))
        chunks = os.path.join(self.tmp, 'chunks')
        self.quiet(chunk.main, [self.src, '--to', chunks, '--max-single', '300', '--limit', '250',
                                '--min-soft', '50'])
        with open(path, 'wb') as f:
            f.write(self.text.encode('utf-8'))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = merge.main(['--self-test', '--manifest', os.path.join(chunks, 'manifest.tsv'), '--src', self.src])
        self.assertEqual(code, 1)
        self.assertIn('DIFFERS', buf.getvalue())

    def test_missing_part_is_reported(self):
        chunks = os.path.join(self.tmp, 'chunks')
        self.quiet(chunk.main, [self.src, '--to', chunks, '--max-single', '300', '--limit', '250',
                                '--min-soft', '50'])
        os.remove(os.path.join(chunks, 'guias__facturacion', 'part02.md'))
        code = self.quiet(merge.main, ['--manifest', os.path.join(chunks, 'manifest.tsv'),
                                       '--parts', chunks, '--to', os.path.join(self.tmp, 'merged')])
        self.assertEqual(code, 1)

    def test_small_document_is_one_chunk(self):
        chunks = os.path.join(self.tmp, 'chunks')
        self.assertEqual(self.quiet(chunk.main, [self.src, '--to', chunks]), 0)
        self.assertEqual(os.listdir(os.path.join(chunks, 'guias__facturacion')), ['part01.md'])


if __name__ == '__main__':
    unittest.main()
