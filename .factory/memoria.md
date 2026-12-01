# Memória da Super Factory

Este arquivo guarda o que a Factory aprendeu trabalhando neste repositório. Ele entra pelos pull requests dela: só vale o que uma pessoa mesclou.

<!-- factory:memoria:inicio -->
## Aprendido pela Factory

_Atualizado pela Super Factory no card C-21 (2026-12-01). Os fatos foram medidos no sandbox; as notas foram relatadas pelo agente e não medidas. Revise no PR: o que você mesclar passa a guiar os próximos cards. A Factory só reescreve este bloco; edite à vontade fora dele._

### Notas
- `tests_clipper.py` roda tudo na importação e precisa de ffmpeg/ffprobe (ou VF_FFMPEG/VF_FFPROBE); sem ffmpeg, `python -m unittest discover` falha só nele. _(C-21)_
- testes de rota sem ffmpeg: use fastapi TestClient com `mock.patch.object(pipeline, "rerender")` (ver `test_trim_validation.py`). _(C-21)_

<!-- factory:memoria:fim -->
