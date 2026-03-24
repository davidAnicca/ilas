# Alinierea secvențelor de ADN

## Obiectiv  
Dezvoltarea unei aplicații în C++ care să genereze două secvențe ADN și să realizeze alinierea lor, evidențiind potrivirile, mutațiile, inserțiile și delețiile.

## Descriere generală  
O secvență de genom este un șir de caractere format exclusiv din simbolurile `A`, `T`, `G`, `C`.  
Alinierea a două secvențe constă în compararea lor și introducerea de „gap-uri” (`-`) astfel încât diferențele structurale (mismatch, inserții, deleții) să devină explicite.

### Exemplu de rezultat:
```text
ATGCTAGC
||| ||||
ATG-TAGC
```

#### Semnificația simbolurilor:
- `|` = potrivire (match)  
- spațiu = nepotrivire (mismatch)  
- `-` = inserție / deleție

### Cerințe funcționale  
Aplicația trebuie să îndeplinească următoarele funcționalități:

1. Să citească fișierul de configurare `config.json`.
2. Să genereze aleatoriu un genom inițial.
3. Să genereze un al doilea genom pornind de la primul, prin aplicarea aleatorie de:
   - inserții  
   - deleții  
   - mutații
4. Să alinieze cele două secvențe obținute.
5. Să afișeze rezultatul alinierii în consola aplicației.

### Configurație  
Fișierul `config.json` trebuie să permită configurarea următorilor parametri:

- lungimea genomului inițial  
- rata de inserție  
- rata de deleție  
- rata de mutație  

Exemplu de fișier de configurare:
```json
{
  "genome_length": 100,
  "insertion_rate": 0.05,
  "deletion_rate": 0.03,
  "mutation_rate": 0.04
}
```

### Algoritm de aliniere (recomandare)  
Pentru etapa de aliniere a secvențelor se recomandă implementarea unuia dintre următoarele algoritmi:

- LCS (Longest Common Subsequence)  
- distanță de editare / Needleman–Wunsch într-o variantă simplificată

### Tehnologii obligatorii  

Proiectul trebuie să utilizeze:

- C++23  
- CMake  
- Conan  
- biblioteca `glaze` pentru procesarea fișierelor JSON  
- `doctest` pentru testare unitară

Dependențele externe (glaze, doctest etc.) trebuie:

- clonate local  
- compilate (build) local  
- integrate prin Conan la nivel local

### Cerințe de implementare  

Codul sursă trebuie să respecte principiile de **modern C++** și **clean code**, incluzând:

- separarea clară a responsabilităților pe module  
- utilizarea adecvată a tipurilor din STL  
- funcții scurte, cu responsabilitate bine definită

### Modelare și diagrame UML  

Înainte de implementare, trebuie să se realizeze următoarele diagrame UML:

- diagramă de utilizare (use case)  
- diagramă de secvență  
- diagramă de clase  

Diagramele trebuie redactate în **PlantUML** și trebuie să descrie arhitectura propusă a aplicației.

Timp de lucru: **1 săptămână**.