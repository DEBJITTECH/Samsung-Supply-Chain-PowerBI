$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$dest=New-Item -ItemType Directory -Force 'Samsung.Report/StaticResources/RegisteredResources'
function Hue($c){[Drawing.ColorTranslator]::FromHtml("#$c")}
function PaintFill($c){[Drawing.SolidBrush]::new((Hue $c))}
function Rounded($x,$y,$w,$h,$r,$c){
 $path=[Drawing.Drawing2D.GraphicsPath]::new()
 $d=2*$r
 $path.AddArc($x,$y,$d,$d,180,90)
 $path.AddArc(($x+$w-$d),$y,$d,$d,270,90)
 $path.AddArc(($x+$w-$d),($y+$h-$d),$d,$d,0,90)
 $path.AddArc($x,($y+$h-$d),$d,$d,90,90)
 $path.CloseFigure()
 $g.FillPath((PaintFill $c),$path);$path.Dispose()
}
function Caption($s,$x,$y,$size,$c,$font='Segoe UI Semibold'){
 $f=[Drawing.Font]::new($font,[single]$size,[Drawing.FontStyle]::Regular,[Drawing.GraphicsUnit]::Pixel)
 $g.DrawString($s,$f,(PaintFill $c),[single]$x,[single]$y);$f.Dispose()
}
function Handset($x,$y,$scale,$shade){
 $state=$g.Save();$g.TranslateTransform($x,$y);$g.ScaleTransform($scale,$scale)
 $g.RotateTransform(14);Rounded 36 116 10 270 5 '9A9EA9';Rounded 37 118 4 260 2 'E2E3ED';$g.RotateTransform(-14)
 Rounded 64 0 189 390 14 'A0A1A3'
 Rounded 66 2 185 386 13 'E9E7E6'
 $br=[Drawing.Drawing2D.LinearGradientBrush]::new([Drawing.Rectangle]::new(68,6,178,376),(Hue 'FBFAFA'),(Hue 'ADA9A6'),70)
 $g.FillRectangle($br,68,7,174,376)
 foreach($a in @(@(96,34,22),@(96,86,22),@(96,138,22),@(141,35,15),@(141,86,15))){
 $u,$v,$rr=$a;Rounded ($u-$rr) ($v-$rr) ($rr*2) ($rr*2) $rr '98999F';$rr-=2
 Rounded ($u-$rr) ($v-$rr) ($rr*2) ($rr*2) $rr '0A0A10'
 $g.FillEllipse((PaintFill '262634'),($u-8),($v-8),17,17);$g.FillEllipse((PaintFill '656584'),($u-5),($v-6),4,4)
 }
 Caption CIRCUIT 99 312 12 B4B0AF
 Rounded 198 0 186 390 12 '989593';Rounded 200 2 182 386 11 '131415'
 Rounded 203 5 176 380 9 $shade
 $g.SetClip([Drawing.Rectangle]::new(203,12,176,366))
 foreach($v in 55,160,255){
 $br=[Drawing.Drawing2D.LinearGradientBrush]::new([Drawing.Rectangle]::new(180,$v,240,210),(Hue '25252A'),(Hue $shade),60)
 $g.FillEllipse($br,190,$v,220,220)
 }
 $g.ResetClip();Rounded 287 10 8 8 4 '151619'
 $g.TranslateTransform(235,370);$g.RotateTransform(-90);Caption 'Orbit' 0 0 49 FFFFFF 'Segoe UI Bold';Caption 'Max' 0 51 48 FFFFFF 'Segoe UI Bold'
 $g.Restore($state)
}
$pages=Get-Content scenes.json -Raw -Encoding UTF8 | ConvertFrom-Json
$i=0
foreach($page in $pages){
 $b=[Drawing.Bitmap]::new(2400,1350);$g=[Drawing.Graphics]::FromImage($b);$g.ScaleTransform(2,2);$g.SmoothingMode='AntiAlias';$g.TextRenderingHint='AntiAliasGridFit';$g.InterpolationMode='HighQualityBicubic';$g.Clear((Hue 'D6E9F0'))
 foreach($cmd in $page.commands){
 $op,$x,$y,$w,$h,$a,$c=$cmd
 switch($op){
 'rect'{Rounded $x $y $w $h $a $c}
 'text'{Caption $a $x $y $w $c $h}
 'img'{
 $state=$g.Save();$g.TranslateTransform($x,$y)
 Rounded 13 94 174 6 3 'D6E9F0'
 if($a -eq 2){
 Rounded 19 18 105 65 6 '235FDE';Rounded 126 39 47 44 6 'B61D22';Rounded 133 45 32 15 3 'D6E9F0'
 foreach($u in 32,127){Rounded $u 68 30 30 15 '152843';Rounded ($u+8) 76 14 14 7 'FFFFFF'}
 }elseif($a -eq 4){
 Rounded 38 68 128 23 10 '152843';Rounded 57 43 42 24 3 '235FDE';Rounded 102 43 42 24 3 'B61D22';Rounded 57 16 42 24 3 'B61D22'
 foreach($u in 44,87,130){Rounded $u 94 36 4 2 '235FDE'}
 }elseif($a -eq 0){
 Rounded 42 15 16 60 2 'B61D22';Rounded 70 6 16 65 2 '152843';Rounded 31 43 140 50 4 '235FDE'
 foreach($u in 41,73,105,137){Rounded $u 55 22 19 2 'D6E9F0'}
 }else{
 Rounded 38 27 124 65 4 '235FDE';Rounded 29 17 142 13 5 '152843';Rounded 65 42 70 50 2 'D6E9F0'
 foreach($u in 71,101){Rounded $u 67 27 23 2 'B61D22';Rounded ($u+10) 67 6 9 1 'FFFFFF'}
 }
 $g.Restore($state)
 }
 'phone'{Handset $x $y $w $h}
 'nav'{$f=[Drawing.Font]::new($h,[single]$w,0,2);$sz=$g.MeasureString($a,$f);if($sz.Width -gt 73){$f=[Drawing.Font]::new($h,[single](72*$w/$sz.Width),0,2);$sz=$g.MeasureString($a,$f)};$g.DrawString($a,$f,(PaintFill $c),[single]($x+38-$sz.Width/2),[single]($y+15-$sz.Height/2))}
 }
 }
 $b.Save("$dest/Scene$i.png",[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$b.Dispose();$i++
}
