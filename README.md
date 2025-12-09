# Sistema de Otimização de Rotas Quântico Híbrido

**Autor:** Luiz Tiago Wilcke

## Descrição
Este projeto implementa um sistema modular para otimização de rotas de entrega em centros urbanos utilizando uma abordagem híbrida Clássico-Quântica. O sistema combina algoritmos quânticos variacionais (QAOA/VQE) implementados com Google Cirq e técnicas clássicas de aprendizado de máquina e heurísticas de otimização.

## Módulos Principais

1.  **Modelagem de Problema**: Converte mapas em grafos e gerencia restrições.
2.  **Quântico Core**: Implementa circuitos QAOA e otimizadores VQE.
3.  **Híbrido**: Realiza pré-processamento (Clustering) e pós-processamento (2-opt).
4.  **Aprendizado**: Prediz parâmetros ótimos para acelerar a convergência quântica.
5.  **Visualização**: Gera gráficos 3D das rotas e diagramas de circuitos.
6.  **Interface**: Simula uma API Gateway e atualizações de tráfego em tempo real.

## Tecnologias Utilizadas
-   **Linguagem**: Python 3
-   **Computação Quântica**: Cirq
-   **Grafos**: NetworkX
-   **Machine Learning**: Scikit-learn
-   **Otimização**: Scipy
-   **Visualização**: Matplotlib

## Como Executar

1.  Instale as dependências:
    ```bash
    pip install cirq networkx numpy scipy matplotlib scikit-learn
    ```

2.  Execute o script principal:
    ```bash
    python main.py
    ```

3.  Os resultados (imagens e relatórios) serão salvos na pasta `resultados/`.

## Estrutura de Arquivos
O projeto segue uma arquitetura modular robusta, separando responsabilidades em diretórios específicos (`modulos/`, `dados/`, `config/`).

---
Desenvolvido por Luiz Tiago Wilcke.
