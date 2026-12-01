param(
    [ValidateSet("agents", "claude", "all")]
    [string]$Target = "all",
    [string]$ProjectDir = ""
)

$ErrorActionPreference = "Stop"
$SkillName = "cs-paper-writing"
$SourceDir = Join-Path $PSScriptRoot $SkillName

if (-not (Test-Path (Join-Path $SourceDir "SKILL.md"))) {
    Write-Error "Cannot find $SourceDir\SKILL.md"
    exit 1
}

function Copy-Skill($DestRoot) {
    $Dest = Join-Path $DestRoot $SkillName
    New-Item -ItemType Directory -Force -Path $DestRoot | Out-Null
    if (Test-Path $Dest) {
        Remove-Item -Recurse -Force $Dest
    }
    Copy-Item -Recurse -Force $SourceDir $Dest
    Write-Host "[OK] Installed $SkillName -> $Dest" -ForegroundColor Green
}

if ($ProjectDir -ne "") {
    if ($Target -eq "agents" -or $Target -eq "all") {
        Copy-Skill (Join-Path $ProjectDir ".agents\skills")
    }
    if ($Target -eq "claude" -or $Target -eq "all") {
        Copy-Skill (Join-Path $ProjectDir ".claude\skills")
    }
} else {
    if ($Target -eq "agents" -or $Target -eq "all") {
        Copy-Skill (Join-Path $env:USERPROFILE ".agents\skills")
    }
    if ($Target -eq "claude" -or $Target -eq "all") {
        Copy-Skill (Join-Path $env:USERPROFILE ".claude\skills")
    }
}
