# MET-03-039 · Ecuación de Clausius-Clapeyron

<sub>[← MET-03-038](clase-038.md) · [Bloque 03: Física y termodinámica de la atmósfera](README.md) · [Índice](../INDICE.md) · [MET-03-040 →](clase-040.md)</sub>

| Bloque | Módulo | Nivel | Duración estimada | Prerrequisitos |
|---|---|---|---|---|
| 🔵 03 · Física y termodinámica de la atmósfera | 5 · Agua, calor latente y segunda ley | intermedio | 90 min | [MET-03-036](clase-036.md) |

> **Pregunta guía:** ¿Por qué cada grado de calentamiento permite que el aire contenga cerca de un 7 % más de vapor de agua?

Derivar e interpretar la relación entre temperatura y presión de vapor de saturación, base para entender nubes, lluvias intensas y el aumento de extremos de precipitación en un clima más cálido.

## 🎯 Objetivos

Al terminar esta clase podrás:

1. Explicar el significado físico de la presión de vapor de saturación y del calor latente de vaporización.
2. Aplicar la forma integrada de Clausius-Clapeyron para calcular la presión de vapor de saturación a una temperatura dada.
3. Estimar la tasa de cambio porcentual de la saturación por grado y compararla con la aproximación de Magnus.
4. Evaluar los límites de usar esta relación para predecir la lluvia de un evento concreto.

## 🔑 Conceptos clave

| Concepto | Definición |
|---|---|
| **Presión de vapor de saturación** | Presión parcial que ejerce el vapor de agua cuando está en equilibrio con una superficie plana de agua líquida a una temperatura dada; depende solo de la temperatura. |
| **Calor latente de vaporización** | Energía por unidad de masa necesaria para convertir agua líquida en vapor sin cambiar su temperatura; unos 2,5 × 10⁶ J/kg a 0 °C. |
| **Equilibrio de fases** | Estado en que el número de moléculas que se evaporan iguala al de las que se condensan, de modo que no hay cambio neto de masa entre fases. |
| **Escalamiento de Clausius-Clapeyron** | Aumento aproximado de 6-7 % por grado Celsius en la capacidad del aire para contener vapor cerca de las temperaturas de superficie. |

## 📖 Desarrollo

### Qué mide la saturación

Imagina un recipiente cerrado con agua líquida y aire. Algunas moléculas de agua tienen energía suficiente para escapar del líquido y otras regresan desde el vapor. Cuando ambos flujos se igualan, el vapor alcanza su presión de saturación, que llamamos e_s. Lo clave es que e_s no depende de cuánto aire haya ni de la presión total: depende de la temperatura, porque la temperatura fija qué fracción de moléculas tiene energía para escapar. Por eso hablar de que el aire «contiene» vapor es una simplificación útil pero imprecisa: lo que limita al vapor es la temperatura del sistema, no una capacidad del aire como si fuera una esponja.

### De la termodinámica a una ecuación

Clausius y Clapeyron obtuvieron, a partir de la igualdad de energía libre de Gibbs entre fases, que la pendiente de la curva de equilibrio es de/dT = L / (T Δv), donde Δv es el cambio de volumen específico al evaporar. Como el vapor ocupa muchísimo más volumen que el líquido, podemos despreciar el volumen del líquido y tratar el vapor como gas ideal, con v = R_v T / e. Sustituyendo, se llega a d(ln e_s)/dT = L / (R_v T²). Esta forma diferencial dice que el cambio relativo de la saturación por grado es L/(R_v T²); a 288 K vale aproximadamente 0,065, es decir, un 6,5 % por grado. Integrando con L constante se obtiene la forma que usaremos para calcular.

### Supuestos y aproximaciones prácticas

La integración supone L constante, aunque en realidad disminuye levemente con la temperatura, y una superficie plana de agua pura. Sobre hielo se usa el calor latente de sublimación, mayor, y por eso e_s sobre hielo es menor que sobre agua a la misma temperatura bajo cero: esa diferencia es el motor del proceso Bergeron-Findeisen en las nubes mixtas. En la práctica operativa se emplean fórmulas empíricas como la de Magnus (Bolton, 1980), e_s = 6,112 exp(17,67 T/(T + 243,5)) con T en °C y e_s en hPa, que reproducen bien los valores tabulados entre −30 y 35 °C. Conviene saber cuál se usa, porque distintos programas pueden dar diferencias de algunas décimas de hPa.

### Por qué importa para el riesgo

Si la temperatura del aire que alimenta una tormenta aumenta, el contenido máximo de vapor crece de forma exponencial, y con él la cantidad de agua que puede condensarse y precipitar. Por eso el IPCC concluye que las precipitaciones extremas diarias tienden a intensificarse alrededor de un 7 % por grado de calentamiento global, aunque la lluvia media global aumenta menos, entre 1 y 3 % por grado, porque está limitada por el balance de energía. La relación no dice cuánto llueve en un evento: eso depende de la dinámica que eleva el aire, de la humedad realmente disponible y de la eficiencia de la precipitación. Confundir la capacidad máxima con la lluvia efectiva es un error frecuente.

## 🧮 Formulación

$$
e_s(T) = e_{s0}\,\exp\left[\frac{L_v}{R_v}\left(\frac{1}{T_0} - \frac{1}{T}\right)\right]
$$

| Símbolo | Significado | Unidad |
|---|---|---|
| $e_s(T)$ | presión de vapor de saturación a la temperatura T | hPa |
| $e_{s0}$ | presión de vapor de saturación de referencia (6,11 hPa a 273,15 K) | hPa |
| $L_v$ | calor latente de vaporización (≈ 2,5 × 10⁶) | J kg⁻¹ |
| $R_v$ | constante de gas del vapor de agua (461,5) | J kg⁻¹ K⁻¹ |
| $T, T_0$ | temperatura absoluta y temperatura de referencia | K |

Dominio de validez razonable: −40 °C a 40 °C sobre agua líquida. Para hielo se reemplaza L_v por el calor latente de sublimación (≈ 2,83 × 10⁶ J kg⁻¹).

## 🗺️ Esquema

Cadena causal desde la temperatura hasta el potencial de lluvia intensa.

```mermaid
flowchart LR
    N0["Aumenta la temperatura"]
    N1["Más moléculas escapan del líquido"]
    N2["Sube e_s de forma exponencial"]
    N3["Más vapor posible en la columna"]
    N4["Mayor agua precipitable potencial"]
    N5["La dinámica decide si llueve"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
```

El último paso es deliberado: la termodinámica fija un techo, pero la lluvia real requiere ascenso del aire y eficiencia de precipitación.

## ✍️ Ejemplo resuelto

**Enunciado.** Calcula e_s a 20 °C y a 21 °C con la forma integrada y estima el aumento porcentual.

1. Convierte a kelvin: T = 293,15 K y T = 294,15 K; T_0 = 273,15 K y e_s0 = 6,11 hPa.
2. Calcula L_v/R_v = 2,5 × 10⁶ / 461,5 ≈ 5417 K.
3. Para 20 °C: 1/273,15 − 1/293,15 = 2,498 × 10⁻⁴ K⁻¹; exponente = 5417 × 2,498 × 10⁻⁴ ≈ 1,353; e_s ≈ 6,11 × e^1,353 ≈ 23,6 hPa.
4. Para 21 °C: 1/273,15 − 1/294,15 = 2,614 × 10⁻⁴ K⁻¹; exponente ≈ 1,416; e_s ≈ 6,11 × e^1,416 ≈ 25,2 hPa.
5. Aumento relativo: (25,2 − 23,6)/23,6 ≈ 0,066.

**Resultado.** e_s pasa de ≈ 23,6 a ≈ 25,2 hPa: un aumento de ≈ 6,6 % por un grado, coherente con L/(R_v T²). Los valores tabulados (23,4 y 24,9 hPa) difieren levemente porque L_v no es exactamente constante.

## 🇨🇱 En Chile

En Chile central, los temporales más dañinos suelen combinar un río atmosférico con isoterma cero alta: aire subtropical cálido y húmedo que llega desde el noroeste. La relación de Clausius-Clapeyron ayuda a entender por qué esos episodios cálidos transportan tanta agua y por qué la lluvia cae como líquida a gran altura en la cordillera, ampliando el área que escurre. En el norte, los episodios de invierno altiplánico dependen de aire húmedo amazónico cuya temperatura condiciona la humedad disponible. La DMC publica radiosondeos de Santo Domingo y Antofagasta que permiten comparar temperatura y humedad en altura.

## ⚠️ Errores frecuentes

- Creer que el aire «retiene» vapor como una esponja: lo que importa es la temperatura, no el aire.
- Usar temperatura en grados Celsius en la forma integrada, que exige kelvin.
- Interpretar el 7 % por grado como aumento de la lluvia media o de un evento concreto.
- Olvidar que sobre hielo la saturación es menor que sobre agua a la misma temperatura.

## 🧪 Práctica: Curva de saturación con una hoja de cálculo o Python

**Materiales:** Hoja de cálculo o Python 3 sin paquetes adicionales.

1. Crea una columna de temperaturas de −30 °C a 40 °C cada 2 °C.
2. Calcula e_s con la forma integrada y con la fórmula de Magnus.
3. Grafica ambas curvas con ejes rotulados (°C y hPa) y una tercera serie con la diferencia porcentual entre fórmulas.
4. Calcula el aumento porcentual de e_s por grado en cada intervalo y grafícalo.
5. Redacta un párrafo que explique qué fórmula usarías y por qué, y qué no permite concluir la curva.

**Producto:** Gráfico rotulado con dos curvas, tabla de diferencias y conclusión de 150 palabras con sus límites.

> [!WARNING]
> **Seguridad:** Ejercicio de escritorio con datos calculados; no requiere observar fenómenos al aire libre.

## 📝 Ejercicios

**1. (básico)** ¿Cuál es e_s aproximado a 0 °C y por qué ese valor sirve como referencia?

<details><summary>Ver solución razonada</summary>

Es ≈ 6,11 hPa. Se usa como referencia porque en el punto triple del agua (≈ 0,01 °C) coexisten las tres fases y el valor está medido con gran precisión, lo que permite integrar la ecuación desde un punto conocido.

</details>

**2. (intermedio)** Una masa de aire a 30 °C tiene presión de vapor de 21 hPa. Calcula la humedad relativa usando Magnus.

<details><summary>Ver solución razonada</summary>

Con Magnus: e_s(30 °C) = 6,112 exp(17,67·30/273,5) ≈ 6,112 × e^1,938 ≈ 42,4 hPa. La humedad relativa es e/e_s = 21/42,4 ≈ 0,50, es decir, alrededor de 50 %. El mismo vapor a 20 °C (e_s ≈ 23,4 hPa) equivaldría a casi 90 %.

</details>

**3. (desafío)** Muestra que d(ln e_s)/dT = L_v/(R_v T²) implica un aumento relativo menor por grado a temperaturas altas que a bajas, y discute qué significa para los trópicos y la Patagonia.

<details><summary>Ver solución razonada</summary>

La tasa relativa es inversamente proporcional a T². A 263 K vale 2,5e6/(461,5·263²) ≈ 0,078 (7,8 %/K) y a 303 K ≈ 0,059 (5,9 %/K). En términos relativos, el aire frío (Patagonia en invierno) es más sensible por grado; pero en términos absolutos el aire tropical gana mucho más vapor por grado, porque parte de un e_s mayor. Ambas lecturas son correctas y deben distinguirse al comunicar.

</details>

## 🔁 Recuperación activa

Responde sin mirar el texto; luego compara.

- ¿De qué variable depende exclusivamente la presión de vapor de saturación?
- ¿Qué dos aproximaciones permiten pasar de la ecuación general a la forma integrada?
- ¿Por qué la lluvia media global no aumenta 7 % por grado?

## ✅ Evaluación

Se aprueba con **70/100** y ninguna falla crítica de seguridad, según la [rúbrica](../../evaluaciones/RUBRICA.md): fundamentos 30 · método 25 · evidencia 20 · incertidumbre 15 · seguridad y comunicación 10. La evidencia es el producto de la práctica y los tres ejercicios resueltos con su razonamiento.

## 📚 Fuentes

- Wallace, J. M. y Hobbs, P. V. (2006). Atmospheric Science: An Introductory Survey (2.ª ed.). Academic Press.
- Bohren, C. F. y Albrecht, B. A. (1998). Atmospheric Thermodynamics. Oxford University Press.
- IPCC (2021). Climate Change 2021: The Physical Science Basis. Contribución del Grupo de Trabajo I al Sexto Informe de Evaluación. Cambridge University Press. https://www.ipcc.ch/report/ar6/wg1/

Catálogo completo de referencias: [bibliografía](../../fuentes/BIBLIOGRAFIA.md).

## 🔚 Cierre

La saturación depende solo de la temperatura y crece de forma casi exponencial, alrededor de 6-7 % por grado. Esa regla explica por qué el aire cálido alimenta lluvias más intensas, pero no reemplaza el análisis dinámico de cada evento. En la próxima clase usaremos e_s para definir la humedad relativa, la razón de mezcla y el punto de rocío.

<sub>Integra temas de la edición de 950 clases: `MET-03-29` Ecuación de Clausius-Clapeyron. Ver [mapeo](../../auditoria/MAPEO_950.md).</sub>

---

<sub>[← MET-03-038](clase-038.md) · [Bloque 03: Física y termodinámica de la atmósfera](README.md) · [Índice](../INDICE.md) · [MET-03-040 →](clase-040.md)</sub>

<sub>Material educativo. No es pronóstico, alerta ni orden de evacuación: ante una amenaza real sigue a SENAPRED y a la autoridad competente.</sub>
