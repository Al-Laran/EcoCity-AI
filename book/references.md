# Источники и инструменты

## Модели и публикации

- [SegFormer B2: карточка NVIDIA на Hugging Face](https://huggingface.co/nvidia/segformer-b2-finetuned-cityscapes-1024-1024).
- [SegFormer: Simple and Efficient Design for Semantic Segmentation with Transformers](https://arxiv.org/abs/2105.15203).
- [Grounding DINO Base: карточка модели](https://huggingface.co/IDEA-Research/grounding-dino-base).
- [Grounding DINO: Marrying DINO with Grounded Pre-Training for Open-Set Object Detection](https://arxiv.org/abs/2303.05499).
- [Hugging Face Transformers pipelines (версия 4.57.1)](https://huggingface.co/docs/transformers/v4.57.1/en/main_classes/pipelines).

## Данные

- [Semantic Segmentation Test Sample](https://huggingface.co/datasets/huggingface/semantic-segmentation-test-sample).
- [TACO dataset](https://huggingface.co/datasets/pictograph/taco), [оригинальный проект](https://github.com/pedropro/TACO), [статья](https://arxiv.org/abs/2003.06975).
- [Mapillary](https://www.mapillary.com/app/), [API](https://www.mapillary.com/developer/api-documentation). Ссылки отдельных исторических снимков и атрибуция требуют сверки; предоставленные URL точки 1 в `data/mapillary_links.md`.
- Синтетические кадры: ChatGPT, 12 сценариев, архив проекта.

## Дальнейшие источники (не использовались в сохранённом запуске)

- [Cityscapes](https://www.cityscapes-dataset.com/).
- [Mapillary Vistas](https://www.mapillary.com/dataset/vistas).

## Среда и оформление

- Python, Google Colab, PyTorch, Transformers, pandas, NumPy, Pillow, Matplotlib.
- [Jupyter Book v1](https://jupyterbook.org/v1/start/build.html), [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Книга статическая: повторный инференс не выполняется.
