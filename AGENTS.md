# Instrucciones para agentes

> [!CAUTION]
> AVISO: Toda propuesta a main pasa obligatoriamente el control del índice de skills. Quien cambie skills/ debe regenerar INDEX.json y llms.txt en la misma propuesta con python3 skills/scripts/build_skills_index.py. La propuesta debe estar al día con main. Solo con el sí de William se puede retirar el workflow del índice, y antes de retirarlo hay que quitar el check obligatorio del ruleset; si no, todas las PR quedarán bloqueadas.

Este aviso forma parte del piloto de `skills/`. Si el piloto se retira, se retira también este archivo, después de quitar el check obligatorio `comprobar-indice` del ruleset y siempre con el sí de William.
