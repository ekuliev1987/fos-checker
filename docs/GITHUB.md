# Публикация в GitHub

Распакуйте архив: одна папка fos-checker/. Создайте новый пустой репозиторий. Перед публикацией убедитесь, что в input/ только синтетические файлы, в reports/ нет результатов реальных работ, нет ключей и личных данных.

Из каталога fos-checker/:
```bash
git init
git add .
git status
git diff --cached --stat
git commit -m "Initial fos-checker MVP"
git branch -M main
git remote add origin https://github.com/<OWNER>/fos-checker.git
git push -u origin main
```

Эти команды выполняет владелец проекта вне агента. Веб-интерфейс GitHub: загрузите содержимое корневой папки, включая .opencode/. Не загружайте сам архив вместо файлов, если требуется рабочая структура репозитория.
