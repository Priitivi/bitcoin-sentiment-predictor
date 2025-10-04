import argparse, numpy as np, pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
from math import sqrt
import matplotlib.pyplot as plt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GRU, Dense

def create_sequences(data, look_back):
    X, y = [], []
    for i in range(len(data) - look_back):
        X.append(data[i:i+look_back, :])
        y.append(data[i+look_back, 0])  # predict price
    return np.array(X), np.array(y)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--look_back", type=int, default=15)
    ap.add_argument("--epochs", type=int, default=50)
    ap.add_argument("--batch_size", type=int, default=256)
    ap.add_argument("--features", nargs="+", default=["price","compound"])  # you can try: price compound pos neg neu
    args = ap.parse_args()

    df = pd.read_csv(args.inp)
    df = df[args.features].astype("float32")

    scaler = MinMaxScaler((0,1))
    scaled = scaler.fit_transform(df.values)

    X, y = create_sequences(scaled, args.look_back)
    split = int(len(X) * 0.8)
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    model = Sequential([
        GRU(32, return_sequences=True, input_shape=(args.look_back, len(args.features))),
        GRU(32, return_sequences=True),
        GRU(32),
        Dense(1),
    ])
    model.compile(loss="mean_squared_error", optimizer="adam")
    hist = model.fit(X_train, y_train, epochs=args.epochs, batch_size=args.batch_size, verbose=0)

    train_pred = model.predict(X_train, verbose=0)
    test_pred = model.predict(X_test, verbose=0)

    # inverse transform
    def invert(pred, X_slice):
        # recreate array with same num features where col0 is pred
        pad = np.zeros((pred.shape[0], scaled.shape[1]))
        pad[:,0] = pred[:,0]
        inv = scaler.inverse_transform(pad)[:,0]
        return inv

    train_pred_inv = invert(train_pred, X_train)
    test_pred_inv = invert(test_pred, X_test)

    # true y inverse
    y_train_pad = np.zeros((y_train.shape[0], scaled.shape[1]))
    y_train_pad[:,0] = y_train
    y_train_inv = scaler.inverse_transform(y_train_pad)[:,0]

    y_test_pad = np.zeros((y_test.shape[0], scaled.shape[1]))
    y_test_pad[:,0] = y_test
    y_test_inv = scaler.inverse_transform(y_test_pad)[:,0]

    rmse_train = sqrt(mean_squared_error(y_train_inv, train_pred_inv))
    rmse_test = sqrt(mean_squared_error(y_test_inv, test_pred_inv))
    print(f"GRU RMSE -> train: {rmse_train:.2f} | test: {rmse_test:.2f}")

    # Plot
    plt.figure()
    plt.plot(y_train_inv, label="train_actual")
    plt.plot(train_pred_inv, label="train_pred")
    plt.plot(range(len(y_train_inv), len(y_train_inv)+len(y_test_inv)), y_test_inv, label="test_actual")
    plt.plot(range(len(y_train_inv), len(y_train_inv)+len(y_test_inv)), test_pred_inv, label="test_pred")
    plt.legend()
    plt.title(f"GRU Prediction (features={args.features})")
    plt.xlabel("Days")
    plt.ylabel("BTC Price (USD)")
    plt.tight_layout()
    out_plot = "data/processed/gru_prediction.png"
    plt.savefig(out_plot, dpi=160)
    print(f"Saved plot -> {out_plot}")

if __name__ == "__main__":
    main()
