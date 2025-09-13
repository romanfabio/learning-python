# csv processor

with open('data/numbers.csv') as f:
    headers = f.readline().replace('\n','').split(',')

    metrics = {}
    for h in headers:
        metric = {'min': None, 'max': None, 'avg': None}
        metrics[h] = metric

    while True:
        line = f.readline()
        if len(line) == 0:
            break

        numbers = line.replace('\n','').split(',')
        i = 0
        while i < len(numbers) and i < len(headers):
            n = float(numbers[i])
            h = headers[i]

            if(metrics[h]['min'] is None or float(metrics[h]['min']) > n):
                metrics[h]['min'] = n
            if(metrics[h]['max'] is None or float(metrics[h]['max']) < n):
                metrics[h]['max'] = n
            if(metrics[h]['avg'] is None):
                metrics[h]['avg'] = n
            else:
                metrics[h]['avg'] += n

            i += 1

    for val in metrics.values():
        val['avg'] = val['avg'] / i

    print(metrics)