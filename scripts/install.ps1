# Pembungkus tipis: satu logika di tools/install_skills.py.
param([string]$Target = "")
$RepoRoot = Split-Path -Parent $PSScriptRoot
if ($Target -ne "") {
  python "$RepoRoot/tools/install_skills.py" --target $Target
} else {
  python "$RepoRoot/tools/install_skills.py"
}
exit $LASTEXITCODE
