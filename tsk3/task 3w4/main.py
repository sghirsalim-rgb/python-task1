# Fichier : main.py (Placé dans workshop4/)

# Importation du package. Nous l'appelons 'task3' car c'est le nom du dossier.
import task3.text_handler as th
import task3.file_handler as fh
import os

TEST_FILENAME = "package_test_file.txt"

print("--- Début des tests du Package 'task3' (Tâche 3) ---")
print("----------------------------------------------------\n")

# --- A. Test du sous-module 'text_handler' ---
print(">>> A. Test de task3.text_handler")
text_test = "This is a modular package for Python."
palindrome_test = "level"

print(f"1. Palindrome ('{palindrome_test}'): {th.is_palindrome(palindrome_test)}")
print(f"2. Nombre de voyelles: {th.count_vowels(text_test)}")
print("-" * 35)

# --- B. Test du sous-module 'file_handler' ---
print(">>> B. Test de task3.file_handler")
file_content = "Ligne 1.\nLigne 2: Test du package.\n"

# Nettoyage initial
if fh.file_exists(TEST_FILENAME):
    fh.delete_file(TEST_FILENAME)

# 1. Écriture
fh.write_file(TEST_FILENAME, file_content)
print(f"1. Fichier créé: {fh.file_exists(TEST_FILENAME)}")

# 2. Compter les lignes
print(f"2. Nombre de lignes: {fh.count_lines(TEST_FILENAME)}")

# 3. Suppression
fh.delete_file(TEST_FILENAME)
print(f"3. Fichier supprimé: {not fh.file_exists(TEST_FILENAME)}")
print("-" * 35)

print("\n--- Fin des tests du Package 'task3' ---")
