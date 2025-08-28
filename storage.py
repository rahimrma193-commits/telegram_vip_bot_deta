import os, json, datetime, threading

class Storage:
    def __init__(self, path='payments.json'):
        self.path = path
        self._lock = threading.Lock()
        if not os.path.exists(self.path):
            with open(self.path, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False)

    def append(self, record):
        with self._lock:
            data = self._read()
            data.append(record)
            with open(self.path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    def read_all(self):
        with self._lock:
            return self._read()

    def _read(self):
        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []

    @staticmethod
    def now():
        return datetime.datetime.utcnow().isoformat() + "Z"
