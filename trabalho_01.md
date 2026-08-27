# Trabalho 01 - TDD e Testes de Propriedade

## Funcao escolhida

`normalize_batch(scores)` aplica normalizacao min-max a um lote de scores:

```text
(score - minimo) / (maximo - minimo)
```

A implementacao esta em [normalize_batch.py](normalize_batch.py). Os testes estao em [test_normalize_batch.py](test_normalize_batch.py).

## Como executar

```bash
python -m pip install -r requirements.txt
python -m pytest -q test_normalize_batch.py
python -m pytest -q buggy_demo.py
```

## Ciclo TDD

O historico Git registra um commit por fase:

- `red: add failing normalization test`: teste inicial escrito antes da funcao; falha com `ModuleNotFoundError`.
- `green: implement min-max normalization`: implementacao minima da formula; o teste passa.
- `refactor: validate scores and add property tests`: casos limite, validacoes, testes de propriedade, mutante e documentacao.

### Red

O primeiro teste verifica que os extremos sao mapeados para zero e um:

```python
def test_normalize_batch_maps_min_to_zero_and_max_to_one():
    assert normalize_batch([0.0, 5.0, 10.0]) == [0.0, 0.5, 1.0]
```

Executar nessa fase produz `ModuleNotFoundError: No module named 'normalize_batch'`, pois a funcao ainda nao existia.

### Green

Foi implementado o minimo necessario: calcular `min`, `max`, `span` e aplicar a formula. O teste inicial passou.

### Refactor

A versao final converte os valores uma vez, valida entradas invalidas, trata lote constante e preserva a lista recebida. Os testes de propriedade foram adicionados depois dos exemplos passarem.

## Testes de propriedade

O Hypothesis gera listas de floats finitos, incluindo valores negativos, positivos, repetidos e listas constantes.

### Limites

Para qualquer lote valido e nao vazio, cada saida deve estar em `[0, 1]`.

### Ordem relativa

Se `scores[i] <= scores[j]`, entao a normalizacao tambem deve satisfazer `result[i] <= result[j]`. Isso e uma invariante da transformacao min-max.

### Pureza

Para qualquer lote valido, a funcao nao deve alterar a lista recebida. Essa propriedade protege a decisao de manter a funcao pura.

## Prova contra uma versao bugada

[buggy_demo.py](buggy_demo.py) contem um mutante que usa `maximum` como denominador, em vez de `maximum - minimum`.

```python
return [(score - minimum) / maximum for score in scores]
```

Ao executar `python -m pytest -q buggy_demo.py`, o Hypothesis reduz a falha para `scores=[0.0]`, causando `ZeroDivisionError`. A entrada e valida para a funcao correta, que retorna `[0.0]`, portanto a propriedade encontra um bug real do mutante.

## Decisoes de design

- **Lote vazio:** rejeitado com `ValueError`, porque nao existe minimo nem maximo.
- **NaN, inf e -inf:** rejeitados com `ValueError` para impedir resultados fora dos limites.
- **Lote constante:** todos os valores viram `0.0`, evitando divisao por zero.
- **Tipo numerico:** itens sao convertidos para `float`, produzindo saida homogenea.
- **Empates:** recebem a mesma saida e preservam a ordem relativa.
- **Pureza:** a lista de entrada nao e alterada.
- **Escopo:** minimo e maximo sao calculados no proprio lote, conforme o exercicio.
