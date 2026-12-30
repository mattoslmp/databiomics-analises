# Transposons — Ep. 1: os genes saltadores (LINE-1) (palavra-chave: SALTO)

Pacote completo do Ep. 1 da série de transposons da Databiomics — o material
prometido a quem comenta **SALTO**.

## O que tem nesta pasta

| Arquivo | O que é |
|---|---|
| `fontes-transposons-l1.md` | O dossiê completo: fontes artigo por artigo, o mecanismo copia-e-cola e os números conferidos |
| `render_pdb_transposons.py` | O código PyMOL dos clipes das estruturas REAIS das proteínas do LINE-1 girando (ORF1p e ORF2p) |
| `render_9hdr_resume.py` | Retomada do render da ORF2p (9HDR) |
| `assets/pdb/2YKO.cif` | ORF1p humana (trímero parcial, res. 104–330) — estrutura oficial do RCSB |
| `assets/pdb/9HDR.cif` | Complexo ORF2p–DNA–RNA do TPRT — estrutura oficial do RCSB |
| `requirements-renders.txt` | Como montar o ambiente de renderização |

## Resultados esperados — os números do vídeo

- O **LINE-1 é o único retrotransposon autônomo ainda ativo** em humanos.
- São **~500 mil cópias** dele no genoma — **17% de todo o nosso DNA**.
- Umas **80–100 cópias ainda ativas** em cada pessoa.
- A prova clássica: em 1988, um LINE-1 foi achado **dentro do gene da
  coagulação** de pacientes com hemofilia A (Kazazian et al., *Nature* 1988,
  DOI 10.1038/332164a0).
- Estruturas mostradas girando no vídeo: **PDB 2YKO** (ORF1p) e **PDB 9HDR**
  (ORF2p ligada a DNA e RNA).

## Como rodar os renders

```bash
pip install pymol-open-source
xvfb-run python render_pdb_transposons.py   # gera clip-orf1p-2yko.mp4 e clip-orf2p-9hdr.mp4 (1080×1920)
```

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
