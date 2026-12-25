# sha2

The SHA-2 digests for Foundation programs: SHA-224, SHA-256, SHA-384, SHA-512 and SHA-512/256, with
the message authentication codes made of them. It is written in Foundation alone, so it works on
every target.

- `Sum` returns the digest of data that is all there.
- `New` starts a digest of data that comes in parts: `Write` adds one and `Sum` returns the digest
  so far.
- `Hmac` returns the code of a message under a key. Compare codes with `bytes.ConstantTimeEqual`.
- `Size` and `BlockSize` tell the bytes of each function.

It reads several megabytes a second. For large files with SHA-256, `NewSha256` of `std.bytes` is
faster.

## Use

```
dependency sha2 ^0.1.0 registry foundation
```

```foundation
import sha2
import std.bytes

fn signature(key bytes.Bytes, message String) own bytes.Bytes {
    sha2.Hmac(.SHA512, key, bytes.FromText(message))
}
```

`python3 main.py` in `gen/` prints the test vectors: digests and codes of 303 lengths as Python makes
them.

## License

MIT OR Apache-2.0.
