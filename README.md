# Electron Drift Dynamics Simulation

How quickly does electron drift fade after an electric field is switched off? I modeled a 10 V/m field applied for 5 ns, followed by 5 ns with the field off. With a 10 ps time step, the mean drift velocity changed from **−1747.26 m/s** at switch-off to **−11.48 m/s** at the end of the simulation.

![Applied field, drift velocity, fraction of steady drift, and absolute error](results.png)

[Read the project report in Turkish](report.pdf) · [View the Python code](simulation.py)

## Model

The state and output are the mean drift velocity $v$. The input is the spatially uniform electric field $E(t)$.

$$
\\frac{dv}{dt}=\\frac{q}{m}E(t)-\\nu v, \\qquad v(0)=0
$$

The negative electron charge explains the direction of drift. I assumed linear damping with a constant collision frequency of $10^9$ per second, giving a time constant of 1 ns. The model is linear and time-invariant because the coefficients stay constant as the field switches. The field and collision frequency are illustrative values.

## Run

From the repository root with Python 3 installed, run

```bash
python -m pip install -r requirements.txt
python simulation.py
```

The script prints the velocities and maximum errors, writes `results.png`, and displays the plots. The report uses the original output filename `sonuclar.png`.

## Numerical check

I compared forward Euler with the exponential solution on both sides of the switch. Halving the time step roughly halved the maximum error, consistent with first-order convergence.

| Time step | Maximum absolute error |
| ---: | ---: |
| 40 ps | 13.16 m/s |
| 20 ps | 6.52 m/s |
| 10 ps | 3.25 m/s |

## References

The steady drift relation comes from Eq. 3.3 in the thesis below. I added the linear damping assumption to study the transient response.

- B. B. Alagöz (2011). *Değişken Gradyanlı Elektriksel Alanda Meydana Gelen Uzay Yüklerinin Modellenmesi ve Benzetimi*. MSc thesis, İnönü University, pp. 30–31.
- B. B. Alagöz (2025). *Kontrol Teorisi Ders Notları*, Ders Notu 2, İnönü University, pp. 11–13.

Emirsultan Boğatekin · Control Theory · İnönü University
