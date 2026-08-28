param(
  [Parameter(Mandatory = $true)]
  [string]$InputPptx,
  [Parameter(Mandatory = $true)]
  [string]$OutputPdf
)

$ErrorActionPreference = "Stop"
$resolvedInput = [System.IO.Path]::GetFullPath($InputPptx)
$resolvedOutput = [System.IO.Path]::GetFullPath($OutputPdf)

if (-not (Test-Path -LiteralPath $resolvedInput -PathType Leaf)) {
  throw "Input PPTX does not exist: $resolvedInput"
}

$outputDirectory = [System.IO.Path]::GetDirectoryName($resolvedOutput)
[System.IO.Directory]::CreateDirectory($outputDirectory) | Out-Null

$powerPoint = $null
$presentation = $null
try {
  $powerPoint = New-Object -ComObject PowerPoint.Application
  $presentation = $powerPoint.Presentations.Open($resolvedInput, $true, $false, $false)
  # ppSaveAsPDF = 32. SaveAs is more reliable than the overloaded
  # ExportAsFixedFormat method through PowerShell COM binding.
  $presentation.SaveAs($resolvedOutput, 32)
} finally {
  if ($null -ne $presentation) {
    $presentation.Close()
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($presentation) | Out-Null
  }
  if ($null -ne $powerPoint) {
    $powerPoint.Quit()
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($powerPoint) | Out-Null
  }
  [GC]::Collect()
  [GC]::WaitForPendingFinalizers()
}

if (-not (Test-Path -LiteralPath $resolvedOutput -PathType Leaf)) {
  throw "PowerPoint did not produce a PDF: $resolvedOutput"
}
