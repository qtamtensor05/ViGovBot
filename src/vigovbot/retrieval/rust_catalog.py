"""Rust procedure ranking compiled to WebAssembly; one immutable catalog per instance."""
from functools import lru_cache
from pathlib import Path
import struct
from threading import Lock


@lru_cache(maxsize=1)
def _module():
    from wasmtime import Engine, Module

    engine = Engine()
    return engine, Module.from_file(engine, Path(__file__).with_name("catalog_index.wasm"))


class RustCatalog:
    def __init__(self, rows):
        from wasmtime import Instance, Store

        engine, module = _module()
        self.store = Store(engine)
        self.exports = Instance(self.store, module, []).exports(self.store)
        self.lock = Lock()
        self.codes = [code for code, _ in rows]
        self._write("\n".join(name for _, name in rows))
        self.exports["build"](self.store)

    def _write(self, text):
        data = text.encode("utf8")
        address = self.exports["reserve_bytes"](self.store, len(data))
        self.exports["memory"].write(self.store, data, address)

    def discover(self, words):
        with self.lock:
            self._write(" ".join(words))
            size = self.exports["search"](self.store)
            address = self.exports["result_ptr"](self.store)
            data = self.exports["memory"].read(self.store, address, address + size)
        return [self.codes[row] for row, in struct.iter_unpack("<I", data)]
