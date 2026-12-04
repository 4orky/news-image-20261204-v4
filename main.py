import hashlib
import os
import shutil
import struct
import sys


class EntryPublisher:
    def __init__(self):
        self.here = os.path.dirname(os.path.abspath(__file__))
        self.source = os.path.join(self.here, "entry.png")
        self.outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        self.target = os.path.join(self.outdir, "entry.png")
        self.blob = b""
        self.digest = ""
        self.limit = 1024 * 1024

    def load_blob(self):
        handle = open(self.source, "rb")
        try:
            self.blob = handle.read()
        finally:
            handle.close()

    def check_magic_and_size(self):
        head = self.blob[:24]
        magic = b"\x89PNG\r\n\x1a\n"
        if head[:8] != magic:
            raise ValueError("bad png magic")
        width, height = struct.unpack(">II", head[16:24])
        if width != 1024 or height != 1024:
            raise ValueError("bad dimensions")

    def check_limit(self):
        if len(self.blob) > self.limit:
            raise ValueError("file too large")

    def publish_copy(self):
        os.makedirs(self.outdir, exist_ok=True)
        shutil.copyfile(self.source, self.target)

    def verify_copy(self):
        handle = open(self.target, "rb")
        try:
            copied = handle.read()
        finally:
            handle.close()
        if copied != self.blob:
            raise ValueError("copy mismatch")

    def summarise(self):
        worker = hashlib.new("sha256")
        worker.update(self.blob)
        self.digest = worker.hexdigest()

    def run_checks(self):
        table = [
            ("load", self.load_blob),
            ("magic-size", self.check_magic_and_size),
            ("limit", self.check_limit),
            ("publish", self.publish_copy),
            ("verify", self.verify_copy),
            ("digest", self.summarise),
        ]
        for label, step in table:
            try:
                step()
            except Exception as problem:
                sys.stderr.write("check failed at " + label + ": " + str(problem) + "\n")
                sys.exit(1)

    def report(self):
        line = "entry.png -> " + self.target + ": " + str(len(self.blob)) + " bytes, sha256 " + self.digest + "\n"
        sys.stdout.write(line)


def main():
    job = EntryPublisher()
    job.run_checks()
    job.report()


if __name__ == "__main__":
    main()
