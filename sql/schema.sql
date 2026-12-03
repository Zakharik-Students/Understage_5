CREATE TABLE IF NOT EXISTS price_log (
	ticker TEXT,
	trade_date DATE, 
	close_price NUMERIC,
	volume INTEGER,
	UNIQUE (ticker, trade_date)
);
