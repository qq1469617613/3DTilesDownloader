import base64


class Tile:
    def __init__(self, uri=None, data=None, download_thunk=None):
        self.uri = uri
        self._data = data
        raw_basename = uri.rsplit('/', 1)[-1][:-4]
        # Sanitize basename to prevent path traversal from untrusted API responses
        self.basename = raw_basename.replace('/', '_').replace('\\', '_').replace('..', '_')
        self.name = base64.decodebytes(f"{self.basename}==".encode()).decode("utf-8")
        self._download = download_thunk

    def __repr__(self):
        is_downloaded = "pending" if self._data is None else "downloaded"
        return f"<Tile:{self.name}:{is_downloaded}>"

    def download(self):
        if not self._data:
            self._data = self._download().content

    @property
    def data(self):
        self.download()
        return self._data
