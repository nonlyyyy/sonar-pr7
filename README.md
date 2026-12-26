# Практична робота №7: SonarQube

Черкасов Михайло, група З-41, варіант 6: калькулятор ІМТ.

## Аналіз (Windows, cmd)

```
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
docker run --rm -e SONAR_HOST_URL=http://host.docker.internal:9000 -e SONAR_TOKEN=ВАШ_ТОКЕН -v "%cd%:/usr/src" sonarsource/sonar-scanner-cli
```

Токен створюється у SonarQube: My Account → Security. У репозиторій його не додавати.
