# Python Tipleri ve mypy Kullanımı

## PEP 484: Tip İpuçları
PEP 484, Python'da statik tip kontrolü için tip ipuçlarını tanımlar. Tip ipuçları, kodun daha okunabilir ve hataların erken tespit edilmesini sağlar. Python 3.5+ ile birlikte gelmiştir.


## Python 3.9+ ve 3.10+ Yenilikleri
- 3.9+: `list[int]`, `dict[str, str]` gibi yerleşik tipler
- 3.10+: `str | None`, `str | int` gibi birleşik tipler

## mypy ile Tip Kontrolü
[mypy](http://mypy-lang.org/) aracı, tip ipuçlarını kontrol ederek hataları erken bulmanızı sağlar.

### Kurulum
```bash
uv add mypy
```

### Kullanım
```bash
uv run mypy dosya.py
```

> **Not:** VSCode Python eklentisini kurduğunuzda, editör otomatik tamamlama, tip ipucu gösterimi ve hata tespiti gibi typing konusunda size yardımcı olur. Kod yazarken tipleri daha rahat görebilir ve hataları hızlıca fark edebilirsiniz.
> **Detay:** VSCode Python eklentisindeki typing desteği, arka planda Pyright motoru sayesinde sağlanır. Pyright, hızlı tip analizi ve hata tespiti ile editörde anında geri bildirim sunar.

## Ty
[Ty](https://github.com/astral-sh/ty), mypy'ın bir alternatifi olarak Astral tarafından geliştirilen, Rust ile yazılmış ve çok hızlı çalışan bir tip denetleyicisidir. Komut satırından Python kodunuzun tiplerini kontrol etmek için kullanılır. Özellikle büyük projelerde hız avantajı sağlar.

> **Not:** Etkinlikte bahsedilen mypyc ve cython örnekleri, proje dizininde `mypyc-and-cython` adlı ayrı bir klasörde yer almaktadır.

## Kaynaklar
- [PEP 484](https://peps.python.org/pep-0484/)
- [Python Typing](https://docs.python.org/3/library/typing.html)
- [mypy](http://mypy-lang.org/)
- [ty (GitHub)](https://github.com/astral-sh/ty)
