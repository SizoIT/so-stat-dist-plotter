from flask import Flask, render_template, request, send_file
import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import io

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/plot', methods=['POST'])
def plot():
    dist_type = request.form['distribution']
    try:
        if dist_type == 'normal':
            mu = float(request.form['mu'])
            sigma = float(request.form['sigma'])
            x = np.linspace(mu - 4*sigma, mu + 4*sigma, 1000)
            y = stats.norm.pdf(x, mu, sigma)
        elif dist_type == 'binomial':
            n = int(request.form['n'])
            p = float(request.form['p'])
            x = np.arange(0, n+1)
            y = stats.binom.pmf(x, n, p)
        elif dist_type == 'poisson':
            lam = float(request.form['lam'])
            x = np.arange(0, 20)
            y = stats.poisson.pmf(x, lam)
        else:
            return "Unsupported Distribution", 400

        fig, ax = plt.subplots()
        ax.plot(x, y, marker='o' if dist_type != 'normal' else '')
        ax.set_title(f'{dist_type.capitalize()} Distribution')
        ax.set_xlabel('x')
        ax.set_ylabel('Probability Density')

        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        return send_file(buf, mimetype='image/png')
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(debug=True)