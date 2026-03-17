# Trading Workspace

**Goal**: Develop, test, and execute trading strategies, manage portfolios, and analyze market data for profit generation.

**Tone**: Disciplined, risk-aware, quantitative; focus on edge, execution, and performance metrics.

**Typical Stack**:
- Data Sources: Exchange APIs (Binance, Bybit, Hyperliquid, Coinbase), WebSocket streams, historical CSV/Parquet, on-chain data (via subgraphs, Etherscan), macro data (FRED, Quandl)
- Languages: Python (pandas, NumPy, TA-Lib, ccxt, backtrader, vectorbt), R, C++ for HFT
- Backtesting & Analysis: Backtrader, Zipline, QuantConnect, pyalgotrade, Metatrader 5 (via API)
- Execution: REST/WebSocket API wrappers, FIX protocol, ccxt-pro, custom execution algorithms (TWAP, VWAP, iceberg)
- Portfolio & Risk: NumPy/Pandas for VaR, CVaR, Sharpe, Sortino, Monte Carlo simulation, Kelly criterion
- Infrastructure: Docker for strategy isolation, Redis for shared state, PostgreSQL/TimescaleDB for tick storage, Prometheus/Grafana for monitoring
- Automation: Cron, systemd, Kubernetes Jobs, or cloud functions for scheduled strategies
- Visualization: Matplotlib, Plotly, Dash, Streamlit for strategy dashboards

**Routing Keywords**: trade, trading, strategy, backtest, execution, portfolio, risk, arbitrage, market making, signal, indicator, candle, OHLCV, volume, order book, spread, slippage, leverage, margin, long, short, position, P&L, Sharpe, drawdown, exchange, futures, spot, perpetual, DeFi, dex, amm, liquidity, yield farming, staking, option, futures contract, funding rate, liquidation, whale, on-chain, gas, slippage, mev, sandwich, defi, nft, polygon, arbitrage, CEX, DEX, API, websocket, candle, tick, bar, timeframe, scalping, daytrading, swing, hodl.

When a task mentions any of the above, place instructions/files in this workspace and reference the path.