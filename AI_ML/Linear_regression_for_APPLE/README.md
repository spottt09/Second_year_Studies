
# Apple Stock Price Prediction (Linear Regression)

A beginner machine learning project that downloads five years of Apple (AAPL) stock data, trains a simple linear regression model on it, and compares the model against a "previous close" baseline.

This project is for learning. It is **not** financial advice, and the model is not meant for real trading.

## What the project does

1. Downloads daily AAPL price history from Yahoo Finance using `yfinance`.
2. Saves the data to `apple_stock_data.csv` and loads it back with pandas.
3. Plots the historical closing price.
4. Creates a `Day` feature (0, 1, 2, ...) to represent time.
5. Splits the data by order: the first 80% for training, the last 20% for testing.
6. Trains a `LinearRegression` model to predict the closing price from the day number.
7. Evaluates the predictions with MAE, MSE, RMSE and R².
8. Compares the model's MAE with a baseline that predicts "tomorrow's price equals today's price".
9. Plots actual vs. predicted prices on the test period.

## Requirements

- Python 3.8 or newer
- An internet connection (to download the stock data)

Libraries:

- numpy
- pandas
- matplotlib
- scikit-learn
- yfinance

## Installation

```bash
pip install numpy pandas matplotlib scikit-learn yfinance
```

## How to run

Save the script as `main.py` (or any name you like), then run:

```bash
python main.py
```

Two plot windows will open one after the other. Close the first window to let the script continue.

## Output

- `apple_stock_data.csv`: the downloaded price history
- `plots/`: an empty folder created for saving figures (the script currently displays plots with `plt.show()` but does not save them)
- Console output: the first rows of data, dataset shape, learned slope and intercept, a sample of predictions, and the evaluation metrics

<img width="1000" height="631" alt="Figure_1" src="https://github.com/user-attachments/assets/1aeae29a-fc37-4f4a-a220-8b962145e712" />


<img width="1000" height="631" alt="Figure_2" src="https://github.com/user-attachments/assets/118d7b68-76d1-44a6-9099-102a8215d02b" />




## Evaluation metrics

| Metric | Meaning |
|---|---|
| MAE | Average size of the prediction errors, in dollars |
| MSE | Average of the squared errors (punishes big mistakes more) |
| RMSE | Square root of MSE, back in dollars |
| R² | How much better the model is than always guessing the average price (1 is perfect, 0 is no better, negative is worse) |

## What to expect

The model fits one straight line through time, so its predictions form a straight diagonal while the real price moves up and down. The baseline ("previous close") will most likely have a much lower MAE, and R² may be low or even negative. This is a useful lesson: a trend line over time has very little predictive power for stock prices.

## Ideas for improvement

- Add lag features, such as the previous day's close or a 5-day moving average.
- Predict daily returns instead of raw prices.
- Try other models, such as Random Forest or Gradient Boosting.
- Save the plots into the `plots/` folder with `plt.savefig("plots/name.png")`.
- Change the ticker symbol to try other companies.

## Concepts practiced

- Downloading and cleaning data with pandas
- Features (X) and target (y)
- Time-ordered train/test split
- Training with `fit()` and predicting with `predict()`
- Evaluating regression models
- Comparing a model with a simple baseline
