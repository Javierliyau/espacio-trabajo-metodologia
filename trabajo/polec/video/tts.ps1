Add-Type -AssemblyName System.Speech
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$items = Get-Content -Raw -Encoding UTF8 (Join-Path $base "tts.json") | ConvertFrom-Json
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoice("Microsoft Sabina Desktop")
$s.Rate = 3
$fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(22050, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
$n = 0
foreach ($it in $items) {
    $s.SetOutputToWaveFile($it.path, $fmt)
    $s.Speak($it.text)
    $s.SetOutputToNull()
    $n++
}
"audios generados: $n"
