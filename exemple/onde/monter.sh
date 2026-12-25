#!/bin/zsh
# Modèle à adapter : attend tes rendus dans 3d/images/ et musique.wav (non fournis, trop lourds) ; écrit dans page/.
# Images et vidéos de Blender -> fichiers légers pour la page
cd "${0:h}"; I=3d/images; P=page; mkdir -p $P/img/ouvre
for f in graphite sel rouge; do cwebp -quiet -q 84 -alpha_q 90 -resize 1100 0 $I/finitions/$f.png -o $P/img/$f.webp & done
for f in sillons coussin arceau; do cwebp -quiet -q 82 $I/matieres/$f.jpg -o $P/img/$f.webp & done
for k in {0..47}; do cwebp -quiet -q 76 -alpha_q 80 $I/eclate/$(printf %03d $k).png -o $P/img/ouvre/$(printf %02d $k).webp; done; cp $P/img/ouvre/47.webp $P/img/ouvert.webp
for s in "" -haut; do [ -f $I/bruit$s/059.jpg -a -f $I/calme$s/047.jpg ] || continue
  cwebp -quiet -q 80 $I/bruit$s/000.jpg -o $P/img/bruit$s.webp; cwebp -quiet -q 82 $I/calme$s/047.jpg -o $P/img/calme$s.webp
  for v in bruit calme; do ffmpeg -v error -y -framerate 30 -i $I/$v$s/%03d.jpg -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -an -vf "scale=out_color_matrix=bt709:out_range=tv" $P/video/$v$s.mp4; done; done; wait
[ -f $P/video/musique.m4a ] || ffmpeg -v error -y -ss 2.5 -i musique.wav -t 5.5 -af "afade=t=in:d=0.01,afade=t=out:st=5:d=0.5" -c:a aac -b:a 128k $P/video/musique.m4a
du -sh $P; ls -la $P/img $P/video | awk '{print $5,$9}'; du -sh $P/img/ouvre
