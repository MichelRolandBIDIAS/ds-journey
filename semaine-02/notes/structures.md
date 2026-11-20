| Propriété | `list` | `tuple` | `set` | `dict` |
|---|---|---|---|---|
| Syntaxe de création | `[1, 2]` | `(1,2)` |`{1,2,3}`| `{0:1,1:2}` |
| Modifiable après création ? |`yes`|`no`|`yes`|`yes`|
| Garde l'ordre d'insertion ? | `yes`|`yes`|`no`|`yes`|
| Accepte les doublons ? |`yes`|`yes`|`no`|`yes only on values not on keys`|
| Accès par indice `x[0]` ? |`yes`|`yes`|`no`|`no`|
| Peut servir de clé de dictionnaire ? |`no`|`yes`|`no`|`no`|
| Complexité de `valeur in x` |`O(n)` |`O(n)` |`O(1)`| `O(1)` |