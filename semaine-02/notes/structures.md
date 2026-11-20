| Propriété | `list` | `tuple` | `set` | `dict` |
|---|---|---|---|---|
| Syntaxe de création | `[1, 2]` | `(1,2)` |`{1,2,3}`| `{0:1,1:2}` |
| Modifiable après création ? |`yes`|`no`|`yes`|`yes`|
| Garde l'ordre d'insertion ? | `yes`|`yes`|`no`|`yes`|
| Accepte les doublons ? |`yes`|`yes`|`no`|`yes only on values not on keys`|
| Accès par indice `x[0]` ? |`yes`|`yes`|`no`|`no`|
| Peut servir de clé de dictionnaire ? |`no`|`yes`|`no`|`no`|
| Complexité de `valeur in x` |`O(n)` |`O(n)` |`O(1)`| `O(1)` |

Choix de la bonne structure

1. Dans ce cas on choisit comme structure le set car sa complexite de recherche est de O(1) ce qui est faible par rapport a celle d'une liste par exemple O(n)

2. Dans ce cas on choisit les listes au vu de sa facilite d'ajout mais aussi son acces via indice et surtout parce qu'elles conservent l'ordre de creation contrairement aux sets par exemple. liste[2] et liste.append(...) sont tous les deux en O(1). La liste est donc efficace pour ces deux opérations. En revanche, chercher une valeur avec in reste en O(n) ;

3. Dans ce cas on preconise les tuples vu qu'ils sont immuables contrairement aux listes. l’immuabilité a une seconde conséquence, celle qui répond au besoin « retrouver le poste dans un dictionnaire ». Parce qu’il est immuable, le tuple est hachable, et peut donc servir de clé. Une liste [lat, lon] ne le peut pas.

4. ici on preconise les dictionnaires vu que la recherche se fait via le numero du client qui est une cle et aussi la complexite est 0(1) contrairement aux listes qui ont une complixite de O(n)