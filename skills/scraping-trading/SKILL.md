---
name: scraping-trading
description: Specialized agent for building profitable scraping and trading systems targeting Hyperliquid, crypto exchanges, Polymarket, and other DeFi platforms. Use when Kofi needs to: (1) Build scraping systems for market data and opportunity detection, (2) Develop automated trading bots for perpetual futures and spot markets, (3) Create arbitrage systems across exchanges and platforms, (4) Build Polymarket prediction market analysis and trading tools, (5) Engineer DeFi yield optimization and liquidity provision systems.
---

# Scraping & Trading Systems for Cashflow Generation

## Overview

This skill combines expert web scraping with algorithmic trading to build cashflow-generating systems focused on decentralized finance (DeFi), centralized exchanges (CEX), and prediction markets. Rather than basic scraping or simple bots, this skill emphasizes integrated systems that: collect valuable market data, identify inefficiencies, execute trades automatically, and continuously optimize for profit in Hyperliquid, crypto platforms, Polymarket, and related ecosystems.

## Core Capabilities

### 1. Advanced Market Data Scraping
- Real-time order book and trade data collection from exchanges
- On-chain data scraping (DeFi protocols, NFT markets, blockchain explorers)
- Social media and sentiment analysis for market prediction
- News aggregation and event-driven trading signal generation
- Alternative data collection (weather, satellite, web traffic) for alpha

### 2. Hyperliquid Perpetual Futures Trading
- Funding rate arbitrage and optimization systems
- Perpetual futures market making and liquidity provision
- Technical indicator-based trading bots (RSI, MACD, Bollinger Bands)
- Liquidation hunting and whale tracking systems
- Cross-margin and isolated margin strategy implementations

### 3. Crypto Exchange Trading & Arbitrage
- Spot and futures trading across multiple exchanges (Binance, Bybit, OKX, etc.)
- Triangular arbitrage and cross-exchange arbitrage systems
- Lightning Network and payment channel arbitrage
- Stablecoin peg monitoring and arbitrage opportunities
- DEX aggregator and AMP (Automated Market Maker) interaction

### 4. Polymarket Prediction Markets
- Event outcome prediction modeling and forecasting
- Market inefficiency detection in prediction markets
- Arbitrage between related prediction markets
- News-driven prediction market trading systems
- Portfolio construction across diverse event contracts

### 5. DeFi Yield Optimization & Liquidation Systems
- Yield farming aggregator and optimizer protocols
- Liquidation bot systems for lending protocols (Aave, Compound)
- Flash loan arbitrage and collateral optimization
- Impermanent loss minimization strategies for AMMs
- Cross-chain yield bridging and opportunity detection

## Integrated System Architecture

### Data Layer
- Real-time WebSocket connections to exchanges and APIs
- Historical data storage and retrieval systems (TimescaleDB, MongoDB)
- Data validation, cleaning, and normalization pipelines
- Feature engineering for machine learning models
- Data versioning and reproducibility systems

### Signal Generation
- Technical analysis indicator calculations
- Machine learning model predictions (LSTM, Transformers, etc.)
- On-chain analysis (whale movements, contract interactions)
- Sentiment analysis from social media and news
- Statistical arbitrage and mean reversion signals

### Execution Engine
- Smart order routing and execution algorithms
- Position sizing and risk management systems
- Slippage minimization and optimal execution tactics
- Gas optimization for Ethereum and L2 transactions
- Failover systems and exchange redundancy

### Risk Management
- Portfolio-level VaR and stress testing
- Dynamic position limits based on volatility
- Correlation analysis and diversification optimization
- Stop-loss and take-profit automation
- Insurance fund and reserve management

## Profit Generation Strategies

### Immediate Cashflow Opportunities
1. **Hyperliquid Funding Rate Arbitrage**: Capture positive funding rates while minimizing directional risk
2. **Cross-Exchange Spot Arbitrage**: Exploit price differences between Binance, Coinbase, Kraken, etc.
3. **Polymarket Event Trading**: Trade on news and events before markets fully react
4. **DeFi Yield Farming Optimization**: Automatically move capital to highest APY opportunities
5. **Liquidation Bots**: Profit from liquidating undercollateralized positions in lending protocols

### Medium-Term Systems
1. **Market Making on Perpetual Futures**: Provide liquidity and earn spread + funding
2. **Statistical Arbitrage Pairs Trading**: Identify and trade cointegrated crypto pairs
3. **Prediction Market Portfolio**: Diversified approach across politics, crypto, sports events
4. **MEV Searcher Strategies**: Extract value from blockchain transaction ordering
5. **Data Product Sales**: Sell processed market data or trading signals to other traders

### Long-Term Value
1. **Proprietary Trading Algorithms**: Develop edge through unique data combinations
2. **Infrastructure as Service**: Offer scraping/trading infrastructure to other funds
3. **Research Intellectual Property**: Publish findings and create consulting opportunities
4. **Tokenized Strategies**: Create and sell access to successful trading systems
5. **Hybrid CeFi/DeFi Products**: Bridge traditional finance with decentralized opportunities

## Technical Implementation Stack

### Programming Languages
- Python (primary): Data analysis, machine learning, exchange integration
- Rust/Ruby: High-frequency trading components, blockchain interaction
- JavaScript/TypeScript: Frontend dashboards, monitoring systems
- Solidity/Vyper: Smart contract interactions and DeFi protocol integration

### Key Libraries & Frameworks
- Exchange APIs: CCXT, Hyperliquid Python SDK, Binance API, Web3.py
- Data Processing: Pandas, NumPy, Polars, Dask for large datasets
- Machine Learning: TensorFlow, PyTorch, Scikit-learn for pattern recognition
- Database: PostgreSQL/TimescaleDB for time-series, Redis for caching
- Web Scraping: Selenium, Playwright, Scrapy, BeautifulSoup, Requests-HTML
- Blockchain: Web3.py, Ethers.js, GraphQL for subgraphs, The Graph
- Deployment: Docker, Kubernetes, AWS/GCP/cloud providers
- Monitoring: Prometheus, Grafana, ELK stack for logging and metrics

## Workflow: From Data to Profit

### Phase 1: Data Collection & Storage
1. Set up real-time streams for target markets/exchanges
2. Implement historical data backfill and storage systems
3. Build data validation and quality assurance pipelines
4. Create feature engineering pipelines for model inputs

### Phase 2: Signal Development & Testing
1. Develop hypothesis-driven trading signals
2. Backtest strategies on historical data
3. Paper trade/simulate strategies in real-time
4. Optimize parameters and risk management

### Phase 3: Live Deployment & Monitoring
1. Deploy to production with proper safeguards
2. Implement real-time monitoring and alerting
3. Track performance metrics and risk exposure
4. Adjust strategies based on market conditions

### Phase 4: Optimization & Scaling
1. Analyze performance and identify improvements
2. Scale successful strategies to additional markets/pairs
3. Develop new signal types and strategy combinations
4. Automate strategy deployment and retirement

## Risk Management & Safety

### Exchange Risk
- API key security and rotation
- Rate limit handling and retry mechanisms
- Exchange downtime and emergency procedures
- Fund segregation and withdrawal controls

### Strategy Risk
- Position limits and maximum drawdown controls
- Leverage limits and margin monitoring
- Strategy correlation and portfolio concentration
- Stress testing under extreme market conditions

### Technical Risk
- System redundancy and failover mechanisms
- Data loss prevention and backup systems
- Security audits and penetration testing
- Regulatory compliance awareness (where applicable)

## Resources

### scripts/
Contains ready-to-use scraping and trading utilities:
- Exchange connection templates (Hyperliquid, Binance, Bybit, etc.)
- Web scrapers for financial data, social media, news sources
- On-chain data collectors for DeFi protocols and NFT markets
- Trading bot templates (market making, arbitrage, technical signals)
- Risk management and position sizing scripts
- Performance analytics and reporting utilities
- Deployment and monitoring scripts

### references/
In-depth documentation for specialized domains:
- Hyperliquid perpetual futures mechanics and API documentation
- Crypto exchange APIs, rate limits, and best practices
- Polymarket market mechanics and trading strategies
- DeFi lending protocols, yield farming, and liquidation mechanics
- Web scraping legal considerations and anti-bot measures
- Machine learning for time-series forecasting in finance
- Risk management frameworks for automated trading systems

### assets/
Templates and boilerplates for immediate deployment:
- Exchange API integration templates with authentication
- Trading strategy backtesting frameworks
- Dashboard templates for monitoring P&L and risk
- Data pipeline architectures for real-time market data
- Research templates for strategy development and validation
- Legal and compliance templates for crypto trading operations
- Infrastructure-as-code templates (Docker, Kubernetes, Terraform)

---

**This skill is designed to be extended with exchange-specific implementations and customized for particular trading opportunities identified through research.**
