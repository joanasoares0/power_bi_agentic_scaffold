<#
.SYNOPSIS
    Checks the semantic models and reports of this repository against best practice rules.

.DESCRIPTION
    Models are checked by Tabular Editor 2, with bpa-rules-semanticmodel.json.
    Reports are checked by FAB Inspector, with bpa-rules-report.json.

    Both tools are Windows programs. The versions in $tools are downloaded to _tools the first time.
    To update one, change its version, address and hash together.
    Every item is checked, even after one fails. The script fails at the end if any did.

.PARAMETER src
    Folders to look in, at any depth. A *.SemanticModel or *.Report folder also works. Default: src

.EXAMPLE
    .\scripts\bpa\bpa.ps1 -src @('.\src')
#>
[CmdletBinding()]
param(
    [string[]] $src = @([IO.Path]::Combine($PSScriptRoot, '..', '..', 'src'))
)

$ErrorActionPreference = 'Stop'

if ($env:OS -ne 'Windows_NT') {
    Write-Warning 'Nothing was checked: Tabular Editor and FAB Inspector only run on Windows.'
    return
}

# Fixed versions: a new release cannot change the result of a pull request by surprise.
$tools = @{
    TabularEditor = @{
        Version = '2.29.0'
        Program = 'TabularEditor.exe'
        Url     = 'https://github.com/TabularEditor/TabularEditor/releases/download/2.29.0/TabularEditor.Portable.zip'
        Sha256  = 'c0d3a7abda4572baaf3aeedf9cb342ce7ad4d9840e6438d6b13df02267d308a4'
    }
    FabInspector  = @{
        Version = '4.2.0'
        Program = 'fab-inspector.exe'
        Url     = 'https://github.com/NatVanG/fab-inspector/releases/download/v4.2.0/win-x64-FabInspCLI.zip'
        Sha256  = '299c491c1c8aa6bf66d938b0aa24d3b1e07885c8d5300db1f2b59a6b51f981ee'
    }
}

function Get-Tool([string] $Name) {
    # Returns the path of the program, and downloads it if this version is not there yet.
    $tool = $tools[$Name]
    $Program = $tool.Program
    $folder = Join-Path (Join-Path $PSScriptRoot '_tools') "$Name-$($tool.Version)"
    $find = { Get-ChildItem $folder -Recurse -File -Filter $Program -ErrorAction SilentlyContinue | Select-Object -First 1 }

    $file = & $find
    if (-not $file) {
        Write-Host "Downloading $Name $($tool.Version)"
        New-Item $folder -ItemType Directory -Force | Out-Null
        $zip = Join-Path $folder 'download.zip'
        Invoke-WebRequest $tool.Url -OutFile $zip -UseBasicParsing
        if ((Get-FileHash $zip -Algorithm SHA256).Hash -ne $tool.Sha256) {
            Remove-Item $zip
            throw "The $Name download is not the expected file: its hash is different. $($tool.Url)"
        }
        Expand-Archive $zip $folder -Force
        Remove-Item $zip
        $file = & $find
    }
    if (-not $file) { throw "$Program is not in the $Name download. Did its content change? $($tool.Url)" }
    $file.FullName
}

function Test-Item([string] $Program, [string] $Arguments) {
    # Tabular Editor is a window program: without -Wait, PowerShell would not wait for its result.
    (Start-Process $Program $Arguments -NoNewWindow -Wait -PassThru).ExitCode -eq 0
}

$items = @(
    foreach ($path in $src) {
        if (-not (Test-Path $path)) { throw "Folder not found: $path" }
        @(Get-Item $path) + @(Get-ChildItem $path -Recurse -Directory) |
            Where-Object { $_.Name -match '\.(SemanticModel|Report)$' }
    }
) | Sort-Object FullName -Unique

if (-not $items) {
    Write-Warning "Nothing was checked: no semantic model or report in $($src -join ', ')."
    return
}

$checked = 0
$failed = @()
foreach ($item in $items) {
    $definition = Join-Path $item.FullName 'definition'
    Write-Host "`nChecking $($item.Name)"

    if ($item.Name -like '*.SemanticModel') {
        # TMDL folder, or the older single file
        if (-not (Test-Path $definition)) { $definition = Join-Path $item.FullName 'model.bim' }
        if (-not (Test-Path $definition)) {
            Write-Warning 'It has no definition folder and no model.bim.'
            $failed += $item.Name
            continue
        }
        $program = Get-Tool 'TabularEditor'
        $rules = Join-Path $PSScriptRoot 'bpa-rules-semanticmodel.json'
        $arguments = '"{0}" -A "{1}" -G' -f $definition, $rules
    }
    else {
        if (-not (Test-Path $definition)) {
            Write-Warning 'Skipped: this report is not in the PBIR format. Convert it in Power BI Desktop.'
            continue
        }
        $program = Get-Tool 'FabInspector'
        $rules = Join-Path $PSScriptRoot 'bpa-rules-report.json'
        $arguments = '-fabricitem "{0}" -rules "{1}" -formats "GitHub"' -f $definition, $rules
    }

    $checked++
    if (-not (Test-Item $program $arguments)) { $failed += $item.Name }
}

if ($failed) { throw "Best practice errors in: $($failed -join ', ')" }
Write-Host "`nNo best practice errors in $checked item(s)."
