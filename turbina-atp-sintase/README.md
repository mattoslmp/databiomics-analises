# A turbina que gira dentro de você — ATP sintase (palavra-chave: TURBINA)

Pacote completo do episódio da Databiomics sobre a **ATP sintase**, a menor
turbina do corpo humano — o material prometido a quem comenta **TURBINA**.

## O que tem nesta pasta

| Arquivo | O que é |
|---|---|
| `fontes-atp-sintase-turbina.md` | O dossiê completo: fontes artigo por artigo, números conferidos e o que é fato × ilustração × opinião |
| `render_pdb_atp.py` | O código PyMOL que gera os clipes da estrutura REAL da ATP sintase humana girando (complexo inteiro + só o rotor) |
| `render_part.py` | Variante de render de parte do complexo, usada na produção |
| `pdb/8H9S.cif` | A estrutura oficial (RCSB PDB 8H9S — ATP sintase humana, crio-EM, Lai et al., *Mol Cell* 2023) |
| `pdb/8H9S_aligned.cif` | A mesma estrutura pré-alinhada (eixo F1→anel-c no eixo Y), usada pelos renders |
| `requirements-renders.txt` | Como montar o ambiente de renderização |

## Resultados esperados — os números do vídeo

Este episódio não roda uma análise numérica própria: os números são da
literatura, conferidos um a um no dossiê (`fontes-atp-sintase-turbina.md`):

- A ATP sintase gira a **~100 voltas por segundo** (Watt et al., *PNAS* 2010).
- **3 ATP por volta** completa; **8 prótons por volta** (anel c de 8 subunidades, o dos vertebrados).
- Somando: **~300 ATP por segundo** por enzima.
- O corpo fabrica e gasta **50–75 kg de ATP por dia**, guardando só dezenas de gramas por vez.
- A rotação do eixo foi **filmada de verdade** em 1997 (Noji et al., *Nature* 1997).
- Prêmio Nobel de Química de 1997: Paul Boyer e John Walker (mecanismo da enzima).
- Estrutura mostrada no vídeo: **PDB 8H9S** (crio-EM, 2,53 Å).

## Como rodar os renders

```bash
pip install pymol-open-source        # ou o PyMOL do seu sistema
xvfb-run python render_pdb_atp.py    # gera os clipes 1080×1920 da estrutura girando
```

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
