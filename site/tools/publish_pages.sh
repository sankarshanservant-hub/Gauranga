#!/bin/sh
# Публикует сайт на GitHub Pages: содержимое site/ (без исходников и инструментов) → корень ветки gh-pages.
# Запуск из корня репозитория: sh site/tools/publish_pages.sh
set -e
ROOT=$(git rev-parse --show-toplevel)
TMP=$(mktemp -d)
cd "$TMP"
git init -q -b gh-pages
cp "$ROOT/site/index.html" "$ROOT/site/style.css" "$ROOT/site/app.js" "$ROOT/site/world.js" "$ROOT/site/world.css" .
mkdir -p assets data
cp -r "$ROOT/site/assets/img" "$ROOT/site/assets/audio" "$ROOT/site/assets/world" assets/
cp -r "$ROOT/site/data/." data/
cp -r "$ROOT/site/vendor" .
# без интернета и установка (README.md): помощник, приглашение, манифест, значки
cp "$ROOT/site/sw.js" "$ROOT/site/offline.js" "$ROOT/site/manifest.webmanifest" .
cp -r "$ROOT/site/icons" .
# версия в адресах файлов: браузер не смешает закэшированную старую страницу с новыми стилями/скриптами/данными
V=$(git -C "$ROOT" rev-parse --short HEAD)-$(date +%s)
sed -i "s#href=\"style.css\"#href=\"style.css?v=$V\"#; s#src=\"app.js\"#src=\"app.js?v=$V\"#; s#href=\"world.css\"#href=\"world.css?v=$V\"#; s#src=\"world.js\"#src=\"world.js?v=$V\"#" index.html
sed -i "s#data/world/\${name}.json\`#data/world/\${name}.json?v=$V\`#" world.js
sed -i "s#data/timeline.json'#data/timeline.json?v=$V'#; s#data/persons.json'#data/persons.json?v=$V'#; s#data/places.json'#data/places.json?v=$V'#; s#data/holyspots.json'#data/holyspots.json?v=$V'#; s#data/library/index.json'#data/library/index.json?v=$V'#; s#data/library/\${key}.json\`#data/library/\${key}.json?v=$V\`#; s#data/parshadas/\${key}.json\`#data/parshadas/\${key}.json?v=$V\`#; s#data/verses/\${name}.json\`#data/verses/\${name}.json?v=$V\`#" app.js
sed -i "s#src=\"offline.js\"#src=\"offline.js?v=$V\"#" index.html
# версия помощника: по ней браузер замечает новую публикацию и заново сохраняет основу сайта
sed -i "s#^const V = 'dev';#const V = '$V';#" sw.js
# опись файлов для работы без интернета (что сохранять сразу, что — по кнопке; отпечатки для обновления скачанного)
python3 "$ROOT/site/tools/files_list.py" . "$V" > data/files.json
grep -q "offline.js?v=$V" index.html && grep -q "const V = '$V';" sw.js && grep -q '"core"' data/files.json || { echo "не удалось подготовить работу без интернета"; exit 1; }
grep -q "world.js?v=" index.html && grep -q "json?v=$V" world.js && grep -q "style.css?v=" index.html && grep -q "timeline.json?v=" app.js && grep -q "json?v=$V" app.js || { echo "не удалось проставить версию"; exit 1; }
# страница: просим браузер всегда сверяться с сервером
sed -i 's#<meta charset="utf-8">#<meta charset="utf-8">\n<meta http-equiv="Cache-Control" content="no-cache">#' index.html
touch .nojekyll
git add -A
git -c user.name="$(git -C "$ROOT" config user.name)" -c user.email="$(git -C "$ROOT" config user.email)" \
  commit -q -m "Сайт «Гаура-лила» из $(git -C "$ROOT" rev-parse --short HEAD)"
git remote add origin "$(git -C "$ROOT" remote get-url origin)"
git push -q -f origin gh-pages
cd "$ROOT" && rm -rf "$TMP"
echo "опубликовано в gh-pages"
