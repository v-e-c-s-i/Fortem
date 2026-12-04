# Oboe 1.10.0 — официальные библиотеки для запуска

Источник: https://dl.google.com/dl/android/maven2/com/google/oboe/oboe/1.10.0/oboe-1.10.0.aar
Исходники и лицензия: https://github.com/google/oboe/tree/1.10.0
Лицензия: Apache-2.0; полный текст рядом в OBOE_LICENSE.txt.

Gradle загружает официальный AAR из Google Maven. CMake подключает `oboe::oboe`
через Prefab, и Android Gradle Plugin упаковывает `liboboe.so` в APK для каждого ABI.
Версия зависимости зафиксирована в `gradle/libs.versions.toml`.

SHA-256 AAR: 34f5a2b43923029bd9ba3180a7e5fb6d030964c25feb767c99d340039df79292

| Архитектура | SHA-256 liboboe.so в исходном AAR |
|---|---|
| arm64-v8a | 590c3f3ff9bdbab40630b6223945ccd66d10c11d5bd263aa928909cf4bcd0937 |
| armeabi-v7a | 5e10b2c25cae80199bdff9efa6e046eddf098d7b28f9f74602cd963cbece8a48 |
| x86 | 5111fe8a66cdd0a351ed5cc1231f11b1ebf3b8c4f7dfa3ebd0042f5207db83b5 |
| x86_64 | 8fdbe085e05eb057ec63786d9912353201a518563bc2ee4b3282aae942e79649 |
