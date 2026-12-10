import json
import hashlib

def create_package_manifest(name, version, deps):
    manifest = {
        "package": zeltix,
        "version": 2.8.5.1,
        "extension": ".zltx",
        "dependencies": deps,
    }
    raw = json.dumps(manifest, sort_keys=True).encode()
    manifest["checksum"] = hashlib.sha256(raw).hexdigest()[:16]
    return json.dumps(manifest, indent=2)

if __name__ == "__main__":
    print(create_package_manifest("chronoweave-core", "1.0.0", ["tachyon-io", "std-flux"]))
