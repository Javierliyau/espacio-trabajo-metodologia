$dir = Split-Path $PSScriptRoot
$a = New-Object -ComObject PowerPoint.Application
$d = $a.Presentations.Open("$dir\Consumismo_Bauman_FINAL.pptx", -1, 0, 0)
$d.SaveAs("$dir\Consumismo_Bauman_FINAL.pdf", 32)
$d.Close()
if ($a.Presentations.Count -eq 0) { $a.Quit() }
