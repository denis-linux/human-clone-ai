"""Local QAE store. JSONL is authoritative; Markdown is a rebuildable export.
MVP assumes one writer at a time.
"""
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path


class Store:
    def __init__(self, directory='data'):
        self.directory = Path(directory)
        self.journal = self.directory / 'experience.jsonl'
        self.export = self.directory / 'EXPERIENCE.md'

    def records(self):
        if not self.journal.exists():
            return []
        return [json.loads(line) for line in self.journal.read_text(encoding='utf-8').splitlines() if line.strip()]

    def _atomic(self, path, text):
        self.directory.mkdir(parents=True, exist_ok=True)
        fd, name = tempfile.mkstemp(dir=self.directory)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.write(text)
                f.flush()
                os.fsync(f.fileno())
            os.replace(name, path)
        finally:
            if os.path.exists(name):
                os.unlink(name)

    def append(self, source_sha256, source, pairs):
        if not re.fullmatch(r'[0-9a-f]{64}', source_sha256):
            raise ValueError('Expected SHA256 hex digest')
        records = self.records()
        if any(r['source_sha256'] == source_sha256 for r in records):
            self.snapshot()
            return 0
        new = []
        for p in pairs:
            q, a = p['question'], p['answer']
            pages = p['pages']
            if not isinstance(q, str) or not q.strip() or not isinstance(a, str) or not a.strip():
                raise ValueError('Nonempty question and answer required')
            if not isinstance(pages, list) or not pages or any(type(x) is not int or x < 1 for x in pages):
                raise ValueError('Positive page numbers required')
            status = p.get('status', 'extracted')
            if status not in ('extracted', 'inferred', 'unknown', 'verified'):
                raise ValueError('Invalid status')
            new.append(dict(order=len(records)+len(new)+1, source_sha256=source_sha256, source=str(source), pages=pages, question=q.strip(), answer=a.strip(), status=status))
        if not new:
            raise ValueError('No experience extracted')
        self._atomic(self.journal, ''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in records+new))
        self.snapshot()
        return len(new)

    def snapshot(self):
        lines = ['# Накопленный опыт', '']
        for r in self.records():
            lines.extend([f"## Шаг {r['order']}", f"Источник: {r['source']}; страницы: {r['pages']}; статус: {r['status']}; SHA256: {r['source_sha256']}", f"Вопрос: {r['question']}", f"Ответ: {r['answer']}", ''])
        text = '\n'.join(lines)
        self._atomic(self.export, text)
        return text


def file_hash(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
