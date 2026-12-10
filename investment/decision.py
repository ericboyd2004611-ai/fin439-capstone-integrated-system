"""Sleeve verdict rule, reused unchanged in logic from Project 2 (changed_input.run / analysis.py).

Fit on the first 24 monthly returns, hold out the rest, compare with equal weight:
ADOPT only if the mandate passes AND the holdout meets the objective with lower volatility
and a shallower drawdown than equal weight; REJECT if the mandate fails or the holdout loses
money with more risk than equal weight; otherwise PILOT.
"""
import portfolio as P


def sleeve_decision(returns, full_sample_returns, objective=P.OBJECTIVE_RETURN, max_weight=P.MAX_WEIGHT):
    cov = None
    est = P.estimate(returns)
    cov = P.covariance_matrix(est["correlation"], est["volatilities"])
    mix = P.lowest_risk_mix(full_sample_returns, cov, objective, max_weight)
    if mix is None or not P.mandate_check(mix["weights"], full_sample_returns, objective, max_weight)["passes"]:
        return "REJECT"
    train, test = returns[:24], returns[24:]
    t = P.estimate(train)
    t_mix = P.lowest_risk_mix(t["returns"], P.covariance_matrix(t["correlation"], t["volatilities"]),
                              objective, max_weight)
    if t_mix is None:
        return "REJECT"
    bt = P.backtest(t_mix["weights"], test)
    perf = P.performance(bt["path"], bt["net_returns"])
    ew = P.backtest(P.equal_weights(len(full_sample_returns)), test)
    ew_perf = P.performance(ew["path"], ew["net_returns"])
    if (perf["annual_return"] >= objective and perf["annual_volatility"] <= ew_perf["annual_volatility"]
            and perf["max_drawdown"] >= ew_perf["max_drawdown"]):
        return "ADOPT"
    if perf["annual_return"] < 0 and perf["annual_volatility"] > ew_perf["annual_volatility"]:
        return "REJECT"
    return "PILOT"
