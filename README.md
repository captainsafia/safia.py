# safia

A tiny Rust crate that exposes two functions:

- `joke()` - returns a dad joke as a string slice.
- `wisdom()` - returns a proverb as a string slice.

## Installation

```bash
cargo add safia
```

## Usage

```rust
fn main() {
    println!("{}", safia::joke());
    println!("{}", safia::wisdom());
}
```

## Publishing to crates.io (Trusted Publishing)

This repository includes `.github/workflows/publish.yml`, which publishes to crates.io using trusted publishing (OIDC) and does not require a long-lived crates.io API token in GitHub secrets.

### One-time crates.io setup

In the crates.io crate settings for `safia`, configure a trusted publisher with:

- Owner: `captainsafia`
- Repository: `safia.py`
- Workflow: `publish.yml`
- Environment (optional but recommended): `crates-io`

> Note: the first ever publish of a new crate still requires a manual API token. After the crate exists and trusted publishing is configured, subsequent publishes can use OIDC only.

### Release flow

1. Bump the version in `Cargo.toml`.
2. Create and push a git tag like `v0.1.1`.
3. The workflow verifies and publishes the crate to crates.io.
