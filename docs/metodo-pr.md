# Método GemBridge aplicado a muse-xkit

Orden de Lucas Mateo Tabares Franco (2026-12-12): muse-xkit es la ruta
oficial para leer enlaces de X en la casa, con fork
([iglm/muse-xkit](https://github.com/iglm/muse-xkit)) y este companion, y
la misma metodología que funcionó con GemBridge para dar pull requests.

1. **Usar de verdad** el repo en la casa: cada enlace de X que Lucas
   comparta se lee con la envoltura aislada (`read`/`comments`).
2. **Registrar fricciones** en `docs/fricciones.md` con fecha, enlace,
   síntoma y evidencia. Sin fricción verdadera no hay pull request.
3. **Puerta antes de codificar**: licencia (MIT), CONTRIBUTING, política
   de IA, asignación, CLA/DCO, reclamantes y duplicados, verificados el
   mismo día. El PR de seguridad upstream #1 ya existe: no duplicarlo.
4. **Reproducir** la fricción de forma mínima y aislada, sin credenciales
   de la casa ni red interna.
5. **Parche mínimo con prueba** en el fork, sin tocar piernas prohibidas
   (`search`/`trends`/`hot`/`scrape`/`watch`) hasta reevaluar seguridad.
6. **Verificador distinto** del productor revisa y ejecuta la prueba.
7. **Pull request** al upstream con límites honestos declarados, y sin
   insistir: el maintainer decide. Solo cuentan los fusionados.
