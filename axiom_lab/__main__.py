import argparse
import json
from .core import residual_score, decision, metrics, zero_cluster_upper


def main():
    parser = argparse.ArgumentParser(description='AXIOM-LAB synthetic reference demo; no GPU measurement')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('demo', help='run an illustrative synthetic example')
    bounds = sub.add_parser('cluster-bound', help='zero-event cluster risk bound')
    bounds.add_argument('clusters', type=int)
    args = parser.parse_args()
    if args.command == 'demo':
        score = residual_score([2.,3.],[1.,1.],[[1.,0.5],[0.,2.]])
        result = {'synthetic':True,'measured':False,'score':score,'decision':decision(score,5.,15.),
                  'thresholds':'arbitrary example, not calibrated',
                  'metrics':metrics([('matched','PASS'),('mismatched','ANOMALY'),('matched','INCONCLUSIVE')])}
    else:
        try: result = {'clusters':args.clusters,'upper_95_cluster_event_risk':zero_cluster_upper(args.clusters)}
        except ValueError as exc: parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))

if __name__ == '__main__':
    main()
