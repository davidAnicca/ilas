TUI “interactive file tree”
====================================================================
-------


Se cere implementarea unei aplicații de tip TUI (Text User Interface) în care:

- afișează structura de fișiere și directoare în format ASCII, similar cu comanda `tree`
- permite navigare interactivă cu tastatura
- permite expand/collapse pe directoare

**Aplicația va fi folosită din linia de comandă**

-------
## Constrângeri tehnice


- Limbaj: **C++23**
- Build system: **CMake** (minim 3.20)
- Gestionare dependențe: **Conan**
- Librărie TUI: se **recomandă** utilizarea **FTXUI** (prin Conan)
- Acces la sistemul de fișiere: `std::filesystem`
- Platformă țintă: Linux

--------------------------
## Comportament funcțional

### 3.1. Lansare

- Executabilul se rulează cu o cale către directorul root:

  ```bash
  filetree_tui .
  ```

- Dacă nu se dă argument:
  - fie se folosește directorul curent `.`
  - fie se afișează un mesaj de usage și se iese cu cod de eroare  
  (alegerea trebuie documentată în README).

### 3.2. Format de afișare (stil `tree` ASCII)

Structura afișată trebuie să folosească doar caractere ASCII: `|`, `-`, `` ` ``, spații.

Exemplu de format cerut:

```text
.
|-- src
|   |-- main.cpp
|   `-- util.cpp
|-- include
|   `-- api.hpp
`-- README.md
```

Reguli:

- Pentru fiecare nivel intermediar:
  - dacă la acel nivel există frați “mai jos”: se afișează `|   `
  - dacă nu mai există frați: se afișează `    `
- Pentru nivelul curent:
  - dacă nodul este **ultimul copil** al părintelui: `` `-- ``
  - altfel: `|-- `
- Nodul root poate fi afișat simplu (`.` sau numele directorului root).

### 3.3. Navigare și interacțiune

Bindings minime necesare:

- `Up`:
  - mută selecția la elementul vizibil anterior (dacă există)
- `Down`:
  - mută selecția la elementul vizibil următor (dacă există)
- `Right` sau `Enter`:
  - dacă elementul selectat este **director**:
    - la prima expandare: se încarcă lista de copii din filesystem (lazy)
    - apoi: se inversează starea (expandat / colapsat) și se actualizează afișarea
  - dacă elementul selectat este **fișier**: comportament minim acceptat = nu face nimic
- `Left`:
  - dacă elementul selectat este director **expandat**:
    - se colapsează acest director
  - altfel (fișier sau director colapsat):
    - se mută selecția la **părintele** nodului, dacă există
- `q` sau `Q`:
  - închide aplicația (se iese din bucla principală cu cod de succes)

### 3.4. Selecție și highlight

- Există **un singur** element selectat la un moment dat.
- Elementul selectat trebuie evidențiat clar (ex: text inversat sau colorat via TUI-lib).
- Highlight-ul nu trebuie să modifice structura ASCII `|--` etc., doar stilul liniei.

### 3.5. Lazy loading

- Copiii unui director se încarcă din filesystem **doar** atunci când directorul este expandat prima dată.
- Ulterior, expand/collapse pe același director trebuie să fie doar operații pe model, fără re-acces la filesystem (decât dacă justifici altfel în documentație).

### 3.6. Edge cases / erori

- Directoare inaccesibile (permisiuni, erori IO):
  - aplicația nu se oprește
  - acel director poate apărea fără copii
  - este acceptabil să se scrie un mesaj pe `stderr`
- Symlink-uri:
  - trebuie evitate ciclurile infinite în arbore
  - poți trata symlink-urile ca fișiere simple sau le poți marca diferit (decizia documentată)
- Directoare foarte mari:
  - nu se construiește arborele complet de la început
  - lazy loading este obligatoriu

--------------------------------------------
## Arhitectură


**Se cere arhitectura aplicației.**

Înainte de implementare, se cer:

1. Definirea modulelor / claselor principale:
   - de exemplu: componentă pentru modelul de date (arbore fișiere), o componentă pentru afișare TUI, o componentă pentru input, o componentă pentru acces filesystem etc.
   - numele și structura exactă sunt la alegerea ta.
2. Definirea responsabilităților fiecărui modul:
   - cine știe de filesystem
   - cine știe de afișare
   - cine coordonează bucla principală și input-ul utilizatorului
3. Cel puțin:
   - o **diagramă UML de clase** cu modulele/clasele propuse și relațiile dintre ele
   - o **diagramă de secvență** pentru un scenariu reprezentativ (ex.: apăsarea tastei Right pe un director și actualizarea afișării)
4. Documentarea arhitectura (diagramă + scurtă descriere textuală) într-un fișier dedicat (ex. `docs/architecture.md` sau similar).

Condiții de arhitectură:

- Separare clară a responsabilităților (filesystem vs. model vs. view vs. input).
- Aplicația nu trebuie să depindă direct de o singură librărie TUI în toate straturile:
  - doar stratul de view poate cunoaște detaliile FTXUI (sau alt framework).
- Modelul de date trebuie să fie utilizabil independent de modul de afișare (fără tipuri FTXUI în model).

----------------------------------------------
## Cerințe de calitate (clean code, siguranță)


- **Const correctness**:
  - metodele care nu modifică stare trebuie marcate `const`
  - parametrii mari sau non-triviali se trec ca `const&` sau `std::string_view` unde are sens
- **RAII**:
  - nu se folosesc `new` / `delete` manual în codul aplicației
  - resursele se gestionează prin smart pointers / obiecte RAII
- **Fără dangling pointers**:
  - ownership clar (ex.: `std::unique_ptr` pentru nodurile arborelui)
  - dacă se folosesc pointeri/raw sau referințe non-owning, trebuie garantat (prin design) că nu devin invalidi:
    - de exemplu, liste derivate (lista de “elemente vizibile”) trebuie regenerate după orice modificare structurală
- **Stil și lizibilitate**:
  - nume semnificative de clase, funcții și variabile
  - funcții scurte, cu responsabilitate clară
  - fără “god object” care știe să facă tot
- **Gestionare erori**:
  - erorile de filesystem se tratează controlat, cu mesaje clare
  - nu se lasă excepții necontrolate să termine aplicația în scenarii normale

---------------------------
## Integrare Conan și CMake


Se cere

1. Configurarea un fișier Conan (`conanfile.py`) care:
   - include FTXUI ca dependență (`[requires]`)
   - folosește `CMakeDeps` și `CMakeToolchain` ca generatoare
2. Configurarea CMakeLists astfel încât:
   - să folosească C++23:

     ```cmake
     set(CMAKE_CXX_STANDARD 23)
     set(CMAKE_CXX_STANDARD_REQUIRED ON)
     set(CMAKE_CXX_EXTENSIONS OFF)
     ```

   - să se integreze fișierele generate de Conan (`conan_toolchain.cmake`)
   - să se găsească și să se lege librăria TUI (ex. FTXUI) pentru partea de view
   - să se activeze warnings stricți (ex.: `-Wall -Wextra -Wpedantic`, eventual `-Werror` în debug)

Un exemplu minim de sequence de build trebuie documentat în README:

```bash
conan install . --output-folder=build --build=missing
cd build
cmake .. -DCMAKE_TOOLCHAIN_FILE=conan_toolchain.cmake
cmake --build .
./filetree_tui .
```

-----------------------------------
## Exemplu de comportament așteptat


Rulare:

```bash
./filetree_tui /home/user/project
```

Posibil output inițial:

```text
/home/user/project
|-- src
|   |-- main.cpp
|   `-- util.cpp
|-- include
|   `-- api.hpp
`-- README.md
```

- Săgețile sus/jos mută selecția între linii.
- `Right` pe un director colapsat îl expandează; pe unul expandat îl poate colapsa (sau doar `Left` colapsează, dacă așa este proiectat).
- `Left` pe un fișier mută selecția la directorul părinte.
- `q` închide aplicația.

Toate cele de mai sus sunt cerințe minime. Modul concret de organizare a codului, a claselor și a pachetelor este responsabilitatea **ta** și trebuie justificat prin arhitectura UML și documentația asociată.

-----------
## Timp de lucru

Proiectul se va prezenta prin 3 iterații:

### 30 Martie 2026
- Arhitectura completă

### 3 Aprilie 2026
- Debug session/sugestii/ajutor
  
### 10 Aprilie 2026
- Programul complet