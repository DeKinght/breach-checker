Data skanu: 2026-12-04
Skaner: Trivy 0.76.0

| Obraz | Rozmiar | HIGH/CRITICAL (wszystkie) | HIGH/CRITICAL (z poprawką) |
| breach-checker-backend:dev | 55.6 MB | 54 / 0 | 7 / 0 |
| breach-checker-backend:prod | 52 MB | 54 / 0 | 7 / 0 |
| breach-checker-frontend:przed | 26.3 MB | 23 / 1 | 23 / 1 |
| breach-checker-frontend:prod | 28.8 MB | 13 / 0 | 13 / 0 |

Frontend buduje się wieloetapowo. Narzędzia kontroli jakości
zostają w etapie `lint`, a obraz końcowy zawiera tylko nginx i pliki strony. Oba obrazy
produkcyjne buduje się z `--pull`. Dla frontendu dało to spadek z 24 do 13 podatności, 
w tym usunięcie jedynej CRITICAL. Backend ma 54 podatności
HIGH, wszystkie z obrazu bazowego `python:3.12-slim`, a nie z naszego kodu.
47 z nich nie ma jeszcze poprawki w dystrybucji, więc nie da się ich usunąć przebudową, można je tylko ocenić albo zmienić
obraz bazowy. Pozostałe podatności z poprawką (7 w backendzie, 13 we frontendzie) znikną,
gdy autorzy obrazów bazowych wydadzą ich nową wersję; wtedy przebudujemy obrazy z `--pull`.
Skan powtarzamy co tydzień oraz po każdej zmianie Dockerfile lub zależności.