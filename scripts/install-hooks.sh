#!/bin/sh
# Install the pre-push hook that runs scripts/check.sh of the pushing checkout.
set -eu
hooks="$(git rev-parse --git-common-dir)/hooks"
mkdir -p "$hooks"
cat > "$hooks/pre-push" <<'H'
#!/bin/sh
check="$(git rev-parse --show-toplevel)/scripts/check.sh"
[ -x "$check" ] || exit 0
exec "$check"
H
chmod +x "$hooks/pre-push"
echo "pre-push hook installed: $hooks/pre-push"
