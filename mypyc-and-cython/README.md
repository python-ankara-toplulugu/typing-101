Type Annotation kullanarak Cython ve Mypyc ile Python Kodlarını Hızlandırma

Bu repo, Cython ve Mypyc kullanarak Python kodlarını nasıl hızlandırabileceğinizi gösteren örnekler içermektedir. Cython, Python kodunu C'ye çevirirken, Mypyc ise Python'un tip anotasyonlarını kullanarak performans iyileştirmeleri yapar.


Adımlar:
1. Ortam Kurulumu:
   - UV'nin kurulu olduğundan emin olun (https://docs.astral.sh/uv/)
   - Aşağıdaki komutla gerekli paketleri yükleyin:
     ```
     uv sync
     ```
2. Mypyc ile Hızlandırma:
   - `primes_mypyc.py` dosyasını inceleyin. Bu dosya, Mypyc kullanarak asal sayıları bulan bir fonksiyon içerir.
   - Aşağıdaki komutla Mypyc ile derleme yapın:
     ```
     uv run mypyc primes_mypyc.py
     ```
    https://mypyc.readthedocs.io/en/latest/introduction.html
    
3. Cython ile Hızlandırma:
    - `primes_cython.py` dosyasını inceleyin. Bu dosya, Cython kullanarak asal sayıları bulan bir fonksiyon içerir.
    - Aşağıdaki komutla Cython ile derleme yapın:
    - ```
     uv run setup.py build_ext --inplace
     ```
    https://cython.readthedocs.io/en/latest/index.html

4. Dosyaları yeniden adlandırma:
   - `primes_cython.py` dosyasını `primes_cython_.py` olarak yeniden adlandırın.
   - `primes_mypyc_py` dosyasını `primes_mypyc_.py` olarak yeniden adlandırın.
   - Bu adımı derlenmiş dosyaların karışmaması için yapıyoruz.


5. Performans Karşılaştırması:
   - `main.py` dosyasını çalıştırarak her iki yöntemin performansını karşılaştırabilirsiniz:
     ```
     uv run main.py
     ```
    
    ```
    Python: Executed 1,000,000 times in 2.0991 seconds
    MyPyC: Executed 1,000,000 times in 0.1983 seconds
    Cython: Executed 1,000,000 times in 0.1126 seconds
    ```

6. Sonuçlar:
    - Yukarıdaki sonuçlar, Mypyc ve Cython'un Python kodlarını ne kadar hızlandırabileceğini göstermektedir. Cython genellikle daha hızlıdır, ancak Mypyc de önemli performans iyileştirmeleri sağlar.
    - Mypyc, sadece tip anotasyonları ekleyerek performans iyileştirmeleri yapar, bu da kodun okunabilirliğini korur.