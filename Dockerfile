FROM python:3.11-slim

# Définir le répertoire de travail
WORKDIR /app

# Copier et installer les dépendances
COPY req.txt .
RUN pip install --no-cache-dir -r req.txt

# Copier le reste du projet
COPY . .

# Exposer le port Flask
EXPOSE 5000

# Lancer l’application
CMD ["python", "app.py"]
