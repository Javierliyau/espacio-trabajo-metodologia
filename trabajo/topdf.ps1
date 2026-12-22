param($i,$o)
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$d = $w.Documents.Open($i, $false, $true)
$d.ExportAsFixedFormat($o, 17)
$d.Close($false); $w.Quit()
