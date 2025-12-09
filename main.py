import time
import sys
import os

# Changer le répertoire de travail vers celui où se trouve le script
os.chdir(os.path.dirname(__file__))

#############################################################################################################################
# QUESTION 1 – Lecture du fichier
#############################################################################################################################

def read_file(file_name):
    values = []
    with open(file_name, 'r') as file:
        for line in file:
            values.append(int(line.strip()))
    return values


#############################################################################################################################
# QUESTION 2 – Comptage O(n²)
#############################################################################################################################

def nombre_occurrences(values_list):
    n = len(values_list)
    iterations = 0
    start_time = time.time()
    occurrences = dict()
    remaining_time = 0

    for i in range(n):
        iterations += 1
        count = 0
        for j in range(n):
            iterations += 1
            if values_list[j] == values_list[i]:
                count += 1
        occurrences[values_list[i]] = count

        elapsed_percentage = (i + 1) * 100 / n
        remaining_percentage = 100 - elapsed_percentage
        current_time = time.time()
        elapsed_time = current_time - start_time

        if elapsed_percentage > 0:
            remaining_time = remaining_percentage * elapsed_time / elapsed_percentage

        if i % max(1, n // 100) == 0:
            sys.stdout.write(
                f"\rProgress: {elapsed_percentage:.2f}%, Elapsed: {elapsed_time:.2f}s, Remaining: {remaining_time:.2f}s"
            )
            sys.stdout.flush()

    end_time = time.time()
    print(f"\n Durée totale du comptage : {end_time - start_time:.5f} secondes")
    print(f"Nombre total d iterations : {iterations}")
    print("Complexite : O(n²)")
    return occurrences


#############################################################################################################################
# QUESTION 4 – Comptage amélioré O(n)
#############################################################################################################################

def nombre_occurrences_ameliore(values_list):
    start = time.time()
    occurrences = {}
    iterations = 0

    for v in values_list:
        iterations += 1
        occurrences[v] = occurrences.get(v, 0) + 1

    end = time.time()
    print("\n Comptage ameliore O(n) ")
    print(f"Temps : {end - start:.5f}s")
    print(f"Nombre d iterations : {iterations}")
    print("Complexite : O(n)")
    return occurrences


#############################################################################################################################
# QUESTION 5 – Selection Sort O(n²)
#############################################################################################################################

def selection_sort(tab):
    arr = tab.copy()
    n = len(arr)
    iterations = 0
    start = time.time()

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            iterations += 1
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    end = time.time()
    print("\n--- Tri par selection (Selection Sort) ---")
    print(f"Temps : {end - start:.5f}s")
    print(f"Iterations : {iterations}")
    print("Complexite : O(n²)")
    return arr


#############################################################################################################################
# QUESTION 6 – Merge Sort O(n log n)
#############################################################################################################################

def merge_sort(tab):
    arr = tab.copy()
    iterations = [0]
    start = time.time()

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            iterations[0] += 1
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def divide(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        return merge(divide(arr[:mid]), divide(arr[mid:]))

    sorted_arr = divide(arr)
    end = time.time()

    print("\n--- Tri par fusion (Merge Sort) ---")
    print(f"Temps : {end - start:.5f}s")
    print(f"Iterations : {iterations[0]}")
    print("Complexite : O(n log n)")
    return sorted_arr


#############################################################################################################################
# QUESTION 7 – Sauvegarde dans un fichier
#############################################################################################################################

def write_to_file(tab):
    with open("valeurs_aleatoires_tries.txt", "w") as f:
        for v in tab:
            f.write(str(v) + "\n")
    print("\n Fichier valeurs_aleatoires_tries.txt cree avec succes.")


#############################################################################################################################
# SCRIPT PRINCIPAL
#############################################################################################################################

if __name__ == "__main__":

    # Lecture du fichier
    valeurs_aleatoires_list = read_file("valeurs_aleatoires.txt")
    n = len(valeurs_aleatoires_list)

    print("Valeurs lues :", valeurs_aleatoires_list[:10], "...")
    print("Longueur de la liste :", n)

    # IMPORTANT : ne pas exécuter O(n²) sur 1 million de valeurs
    # occurrences_on2 = nombre_occurrences(valeurs_aleatoires_list)

    # Comptage O(n)
    occurrences_on = nombre_occurrences_ameliore(valeurs_aleatoires_list)

    # Tri par sélection
    # sorted_selection = selection_sort(valeurs_aleatoires_list)

    # Tri par fusion
    sorted_merge = merge_sort(valeurs_aleatoires_list)

    # Sauvegarde
    write_to_file(sorted_merge)

