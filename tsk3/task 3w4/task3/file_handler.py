import os

def read_file(filename):
    """Retourne le contenu complet du fichier ou None si le fichier n'existe pas."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return None

def write_file(filename, content):
    """Écrit le contenu dans le fichier, écrasant l'existant."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception:
        return False

def append_to_file(filename, content):
    """Ajoute le contenu à la fin du fichier."""
    try:
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception:
        return False

def count_lines(filename):
    """Retourne le nombre de lignes dans le fichier."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return len(f.readlines())
    except FileNotFoundError:
        return 0

def count_words(filename):
    """
    Retourne le nombre total de mots dans le fichier. 
    Les mots sont séparés par des espaces blancs.
    """
    content = read_file(filename)
    if content is None:
        return 0
    # La méthode split() par défaut gère les retours à la ligne et les espaces multiples.
    words = content.split()
    return len(words)

def search_in_file(filename, keyword):
    """
    Retourne une liste des lignes qui contiennent le mot-clé spécifié (insensible à la casse).
    """
    found_lines = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lower_keyword = keyword.lower()
            for line in f:
                if lower_keyword in line.lower():
                    found_lines.append(line.strip())
        return found_lines
    except FileNotFoundError:
        return []

def file_exists(filename):
    """Retourne True si le fichier existe et False sinon."""
    return os.path.exists(filename)

def delete_file(filename):
    """Supprime le fichier du système de fichiers."""
    if file_exists(filename):
        try:
            os.remove(filename)
            return True
        except Exception:
            return False
    else:
        return False
