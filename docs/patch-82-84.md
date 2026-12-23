# Шаг 82-84. Очистка логотипов

В dev с чистым рабочим деревом после 82-82 или 82-83 распакуйте архив рядом с manage.py. Архив включает новый WebP из 82-83 для прежнего адреса. Скрипт меняет только ссылку в about.html и удаляет два проверенных файла. При ошибке остановитесь.

~~~powershell
python docs/cleanup_8284.py --source
python manage.py check --settings=config.settings.dev
git status --short
git add -A -- apps/home/static/home/images/2019/05/09/footer-logo.svg apps/home/static/home/images/2025/06/21/shadow-logo.png apps/home/static/home/images/2025/06/21/shadow-logo.webp apps/home/templates/home/sections/about.html docs/cleanup_8284.py docs/patch-82-84.md
git diff --cached --stat
git commit -m "82-84: удалить старые логотипы и подключить общий логотип в блоке О нас"
git push origin dev
git switch prod
git merge --ff-only dev
git push origin prod
git switch dev
~~~

На Beget в prod из корня проекта в активном окружении

~~~bash
(
set -e
git pull --ff-only origin prod
python manage.py check --settings=config.settings.prod
python manage.py collectstatic --noinput --settings=config.settings.prod
python docs/cleanup_8284.py --static
touch config/tmp/restart.txt
)
~~~

На сайте проверьте главную и каталог. В блоке О нас должен быть тот же адрес, что в шапке, с ?v=8282. Для хранилища ManifestStaticFilesStorage допустим дополнительный хеш в имени. Проверьте два старых адреса, ожидается 404 или 410.

~~~bash
for path in 2019/05/09/footer-logo.svg 2025/06/21/shadow-logo.png; do
  curl -sS -o /dev/null -w '%{http_code} %{url_effective}\n' "https://carstar-rnd.ru/static/home/images/$path"
done
~~~

Если остался HTTP 200, проверьте, куда указывает /static/ на хостинге, и кеш прокси. Скрипт чистит только staticfiles этого проекта. Уже сохранённые в браузерах копии могут оставаться до 30 дней. При следующей смене logo.png обновите версию одновременно в обеих шапках, подвале и about.html.
