#!/usr/bin/env python3
"""Rebuild documents from their rewritten chunks, using the manifest of
chunk.py.

Ported from Precise Technical English 1.0.0 (commit fda6338). Changed from
the English script: the line endings and the final newline of the original
are kept, and the self-test compares bytes (see below).

Usage:
  python3 merge.py --manifest MANIFEST --parts DIR --to DIR [doc-id ...]
  python3 merge.py --self-test --manifest MANIFEST --src SOURCE

Merge: for each document of the manifest (or only the doc-ids given), if
every part DIR/<doc-id>/partNN.md exists, strip the leading and trailing
blank lines of each part, join the parts as the manifest's join_before says
(blank: one blank line between parts; tight: one line break), and write the
result to TO/<rel_path>. The parts are read without newline translation:
the line break used at the joins is the one of the first part (CRLF when
the first part contains a CRLF, LF otherwise), the line breaks inside each
part are kept as they are, and the file ends with one line break when the
last part ends with one (no final line break otherwise). If a part is
missing, the document is not written and the missing parts are reported.

Self-test: copies the chunk files beside MANIFEST to a temporary directory,
merges them, and compares each result with its original in SOURCE, byte for
byte. Results: "ok (byte-identical)"; "ok (not byte-identical: blank-line
differences at joins only: ...)" when the only differences are blank lines
added or removed at a chunk join or at the end of the file; "DIFFERS: ..."
for any other difference, a change of line ending included (exit 1). The
test removes its temporary directory and writes nothing else.

What it proves: that the parts are joined in the planned order and that,
for the unchanged chunks, merging rebuilds the original apart from blank
lines at the joins. It does not check the content of rewritten parts; run
integrity.py on the merged documents for that.

Exit codes: 0 done (or self-test passed); 1 a document is incomplete, a
doc-id is unknown, or the self-test found a difference; 2 usage error.
"""

import argparse
import collections
import difflib
import os
import re
import shutil
import sys
import tempfile


BLANK_RE = re.compile(r"^[ \t]*\r?$")


def read_manifest(path):
    docs = collections.OrderedDict()
    with open(path, encoding="utf-8") as fh:
        header = fh.readline().rstrip("\n").split("\t")
        for line in fh:
            if not line.strip():
                continue
            row = dict(zip(header, line.rstrip("\n").split("\t")))
            d = docs.setdefault(row["doc_id"], {"rel_path": row["rel_path"], "parts": []})
            d["parts"].append(row)
    return docs


def strip_blank_edges(text):
    """text without its leading and trailing blank lines and its final line
    break; the line breaks inside it (LF or CRLF) are kept as they are."""
    lines = text.split("\n")
    while lines and BLANK_RE.match(lines[0]):
        lines.pop(0)
    while lines and BLANK_RE.match(lines[-1]):
        lines.pop()
    if lines and lines[-1].endswith("\r"):
        lines[-1] = lines[-1][:-1]
    return "\n".join(lines)


def read_raw(path):
    """The text of a file with no newline translation (CRLF stays CRLF)."""
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def merge_doc(doc_id, info, out_dir):
    """Return (text, joins, missing). joins = line numbers (1-based, in the
    merged text) of the first line of each part after the first."""
    missing = []
    raws = []
    for row in info["parts"]:
        p = os.path.join(out_dir, doc_id, "part%s.md" % row["part"])
        if not os.path.isfile(p):
            missing.append("part%s.md" % row["part"])
            continue
        raws.append(read_raw(p))
    if missing:
        return None, None, missing
    eol = "\r\n" if raws and "\r\n" in raws[0] else "\n"
    final = eol if raws and raws[-1].endswith("\n") else ""
    out = ""
    joins = []
    for row, raw in zip(info["parts"], raws):
        t = strip_blank_edges(raw)
        jb = row["join_before"]
        if out:
            if jb == "tight":
                out += eol
            else:  # blank (and anything unexpected) -> one blank line
                out += eol + eol
            joins.append(out.count("\n") + 1)
        out += t
    return out + final, joins, []


def run_merge(docs, ids, out_dir, dest_dir, quiet=False):
    results = {}
    bad = False
    for i in ids:
        if i not in docs:
            print("%-58s UNKNOWN doc-id (not in the manifest)" % i)
            bad = True
            continue
        info = docs[i]
        text, joins, missing = merge_doc(i, info, out_dir)
        if missing:
            print("%-58s incomplete: missing %s" % (i, ", ".join(missing)))
            bad = True
            continue
        target = os.path.join(dest_dir, info["rel_path"])
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        results[i] = (target, joins)
        if not quiet:
            print("%-58s merged (%d part(s)) -> %s" % (i, len(info["parts"]), target))
    return results, bad


def self_test(manifest, src):
    docs = read_manifest(manifest)
    chunks_dir = os.path.dirname(manifest)
    tmp = tempfile.mkdtemp(prefix="merge-selftest-")
    failed = False
    try:
        out_dir = os.path.join(tmp, "out")
        dest_dir = os.path.join(tmp, "dest")
        shutil.copytree(chunks_dir, out_dir)
        results, bad = run_merge(docs, list(docs), out_dir, dest_dir, quiet=True)
        failed |= bad
        for i, (target, joins) in results.items():
            with open(os.path.join(src, docs[i]["rel_path"]), "rb") as fh:
                orig_b = fh.read()
            with open(target, "rb") as fh:
                new_b = fh.read()
            if orig_b == new_b:
                print("%-58s ok (byte-identical)" % i)
                continue
            # lines keep their "\r", so a change of line ending is a difference
            orig = orig_b.decode("utf-8").split("\n")
            new = new_b.decode("utf-8").split("\n")
            near = set()
            for j in joins:
                near.update((j - 2, j - 1, j))  # 0-based indices around the join
            allowed_notes, other = [], []
            sm = difflib.SequenceMatcher(None, orig, new, autojunk=False)
            for tag, a1, a2, b1, b2 in sm.get_opcodes():
                if tag == "equal":
                    continue
                only_blank = all(BLANK_RE.match(x) for x in orig[a1:a2] + new[b1:b2])
                at_join = any(k in near for k in range(b1 - 1, b2 + 1))
                at_end = b2 >= len(new) - 1 and a2 >= len(orig) - 1
                desc = "%s orig lines %d-%d / merged lines %d-%d" % (tag, a1 + 1, a2, b1 + 1, b2)
                if only_blank and (at_join or at_end):
                    allowed_notes.append(desc)
                else:
                    other.append(desc)
            if other:
                failed = True
                print("%-58s DIFFERS: %s" % (i, "; ".join(other)))
            elif allowed_notes:
                print("%-58s ok (not byte-identical: blank-line differences at joins only: %s)"
                      % (i, "; ".join(allowed_notes)))
            else:
                failed = True
                print("%-58s DIFFERS: bytes differ outside the lines (line endings or final line break)" % i)
    finally:
        shutil.rmtree(tmp)
    print("self-test %s" % ("FAILED" if failed else "passed"))
    return 1 if failed else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Rebuild documents from rewritten chunks (see chunk.py).",
                                 epilog="Exit 0: done. Exit 1: incomplete, unknown, or self-test difference. "
                                        "Exit 2: usage error.")
    ap.add_argument("doc_ids", nargs="*", help="doc-ids to merge (default: all in the manifest)")
    ap.add_argument("--manifest", required=True, help="manifest.tsv written by chunk.py")
    ap.add_argument("--parts", help="directory with <doc-id>/partNN.md (the rewritten chunks)")
    ap.add_argument("--to", help="output directory for the merged documents")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--src", help="directory of the original documents (for --self-test)")
    args = ap.parse_args(argv)
    if not os.path.isfile(args.manifest):
        sys.stderr.write("merge.py: manifest not found: %s\n" % args.manifest)
        return 2
    if args.self_test:
        if not args.src:
            ap.error("--self-test needs --src")
        return self_test(args.manifest, args.src)
    if not args.parts or not args.to:
        ap.error("--parts and --to are required (or use --self-test)")
    docs = read_manifest(args.manifest)
    _, bad = run_merge(docs, args.doc_ids or list(docs), args.parts, args.to)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
