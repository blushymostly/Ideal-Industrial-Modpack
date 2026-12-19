# Run from minecraft with the supplied gallery and transparent layers in the local mock folder.
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$path=(Resolve-Path 'config/txloader/load/iis/orbit/loading').Path
$src='../.impeccable/mocks/orbit'
$panel=[Drawing.Image]::FromFile((Resolve-Path "$src/layers/panel.png"))
$badge=[Drawing.Image]::FromFile((Resolve-Path "$src/layers/frame22.png"))
foreach($name in 'LANDING1','LANDING2','SPACE1','SPACE2','SPACE3','SPACE4'){
    $back=[Drawing.Image]::FromFile((Resolve-Path "$src/gallery/*-$name.png"))
    $screen=[Drawing.Bitmap]::new(1920,1080)
    $g=[Drawing.Graphics]::FromImage($screen)
    $g.DrawImageUnscaled($back,-64,0)
    $g.DrawImageUnscaled($panel,-90,-228)
    $g.DrawImageUnscaled($badge,688,659)
    $screen.Save("$path/$($name.ToLower()).png",[Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose();$screen.Dispose();$back.Dispose()
}
$panel.Dispose();$badge.Dispose()
