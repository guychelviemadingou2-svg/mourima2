# 💜 Blog Interactif Django

Un système de blog moderne avec fonctionnalités sociales développé avec Django.

## ✨ Fonctionnalités

- 🔐 **Authentification** : Inscription, connexion, déconnexion
- 📝 **CRUD Articles** : Création, lecture, modification, suppression
- 🖼️ **Images** : Upload d'images de couverture
- 💜 **Système de Likes** : Like/Unlike avec toggle
- 💬 **Commentaires Hiérarchiques** : Commentaires et réponses
- 🎨 **Design Violet** : Interface moderne et responsive

## 🚀 Installation

1. **Cloner le projet**
```bash
git clone https://github.com/votre-username/commencement.git
cd commencement
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# ou source venv/bin/activate  # Linux/Mac
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Appliquer les migrations**
```bash
python manage.py migrate
```

5. **Créer un superutilisateur (optionnel)**
```bash
python manage.py createsuperuser
```

6. **Lancer le serveur**
```bash
python manage.py runserver
```

## 🛠️ Technologies

- **Backend** : Django 5.x, Python 3.x
- **Frontend** : Bootstrap 5, HTML5, CSS3
- **Base de données** : SQLite
- **Images** : Pillow

## 📁 Structure

```
commencement/
├── blog/                 # Application principale
├── commencement/         # Configuration Django
├── media/               # Fichiers uploadés
├── requirements.txt     # Dépendances
└── manage.py           # Script Django
```

## 👥 Utilisation

1. Créez un compte ou connectez-vous
2. Rédigez votre premier article
3. Ajoutez une image de couverture
4. Interagissez avec les autres articles (likes, commentaires)

## 📝 Licence

Ce projet est développé dans le cadre d'un exercice éducatif.