import json, os, random, subprocess, sys, time
import numpy as np

ROOT = '/home/claude/clusters'
REC = json.load(open(f'{ROOT}/records.json'))
SYS = {
    'Zn': ('gupta', '0.1477 0.8900 9.689 4.602 1', 'pts_Gupta_Zn', 0.12),
    'Cd': ('gupta', '0.1420 0.8117 10.612 5.206 1', 'pts_Gupta_Cd', 0.12),
    'Dz': ('dz', '5.82 1.280 1.87 1.94 1.10 0.27 16', 'pts_Dzugutov', 0.5),
}
LOG = f'{ROOT}/improvements.log'
os.makedirs(f'{ROOT}/found', exist_ok=True)
os.makedirs(f'{ROOT}/tmp', exist_ok=True)


def load(key, n):
    pot, par, d, T = SYS[key]
    f = f'{ROOT}/raw/{d}/{n}'
    return np.loadtxt(f) if os.path.exists(f) else None


def best_known(key, n):
    # own improvements override the record
    e = REC[key].get(str(n))
    p = f'{ROOT}/found/{key}_{n}.xyz'
    if os.path.exists(p):
        e2 = float(open(p).readlines()[1].split()[1])
        if e is None or e2 < e:
            return e2, np.loadtxt(p, skiprows=2, usecols=(1, 2, 3))
    x = load(key, n)
    return e, x


def write_init(x, path):
    np.savetxt(path, x, fmt='%.10f')


def run(key, n, init_x, steps, seed):
    pot, par, d, T = SYS[key]
    rec, _ = best_known(key, n)
    ini = f'{ROOT}/tmp/{key}_{n}_{seed}.init'
    write_init(init_x, ini)
    out = f'{ROOT}/tmp/{key}_{n}_{seed}.xyz'
    step = 0.35 if pot != 'dz' else 0.3
    r = subprocess.run([f'{ROOT}/src/bh', pot, par, str(n), str(seed), str(steps), str(T), str(step),
                        ini, '0', out, str(rec)], capture_output=True, text=True)
    try:
        e = float(r.stdout.split('E=')[1])
    except Exception:
        return None
    if rec is not None and e < rec - 1e-5:
        os.replace(out, f'{ROOT}/found/{key}_{n}.xyz')
        with open(LOG, 'a') as fh:
            fh.write(f'{time.strftime("%H:%M:%S")} {key} N={n} new {e:.6f} old {rec:.6f} diff {e-rec:.6f}\n')
    else:
        try: os.remove(out)
        except OSError: pass
    try: os.remove(ini)
    except OSError: pass
    return e


def drop_one(x):
    d = np.linalg.norm(x[:, None] - x[None], axis=2)
    c = (d < 1.35 * np.median(np.sort(d, axis=1)[:, 1])).sum(1)
    i = int(np.argmin(c + 0.01 * np.random.rand(len(x))))
    return np.delete(x, i, axis=0)


def main():
    keys = sys.argv[1].split(',')
    nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
    steps = int(sys.argv[4])
    rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 0)
    sweep = 0
    while True:
        sweep += 1
        jobs = [(k, n) for k in keys for n in range(nmin if k != 'Dz' else 60, (nmax if k != 'Dz' else 100) + 1) if str(n) in REC[k]]
        rnd.shuffle(jobs)
        for k, n in jobs:
            mode = rnd.choice(['self', 'up', 'down'])
            if mode == 'self':
                _, x = best_known(k, n)
            elif mode == 'up':
                _, x = best_known(k, n - 1)
                if x is None: continue
            else:
                _, x = best_known(k, n + 1)
                if x is None: continue
                x = drop_one(x)
            if x is None: continue
            run(k, n, x, steps, rnd.randrange(10**6))
        with open(f'{ROOT}/sweeps.log', 'a') as fh:
            fh.write(f'{time.strftime("%H:%M:%S")} {keys} sweep {sweep} done\n')


if __name__ == '__main__':
    main()
