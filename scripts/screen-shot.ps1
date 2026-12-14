# Usage: powershell -NoProfile -File screen-shot.ps1 -OutFile <png path>
# Saves one picture of the whole primary screen, to check that a window the owner should see
# is really on the screen. The picture may show other things on his screen: it stays in this
# folder and is deleted after it has been looked at.
param([Parameter(Mandatory = $true)][string]$OutFile)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$bounds = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$bitmap = New-Object System.Drawing.Bitmap $bounds.Width, $bounds.Height
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)
$graphics.CopyFromScreen($bounds.Location, [System.Drawing.Point]::Empty, $bounds.Size)
$bitmap.Save($OutFile, [System.Drawing.Imaging.ImageFormat]::Png)
$graphics.Dispose()
$bitmap.Dispose()
"saved: $OutFile ($($bounds.Width) x $($bounds.Height))"
