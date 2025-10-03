FILENAME = "listes.csv"

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    
    f = open(filename, "r")
    lines = f.readlines()
    f.close()
    data = []
    for line in lines:
        line = line.strip()
        if line:
            l = [int(x) for x in line.split(";")]
        else:
            l = []
        data.append(l)
    return data
    

def get_list_k(data, k): 
    return data[k]

def get_first(l):
    return l[0]

def get_last(l):
    return l[-1]

def get_max(l):
    s = l[0]
    for i in range (len(l)):
        if l[i] > s:
            s = l[i]
    return s

def get_min(l):
    m = l[0]
    for i in range (len(l)):
        if l[i] < m:
            m = l[i]
    return m

def get_sum(l):
    return sum(l)


#### Fonction principale


def main():
    data = read_data(FILENAME)
    for i, l in enumerate(data):
         print(i, l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()