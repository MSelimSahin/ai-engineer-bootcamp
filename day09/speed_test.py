from day09.timing import measure
from day08.models import KNNClassifier, NearestCentroidClassifier
from day05.iris_analysis import train_test_split, load_csv

if __name__ == "__main__":

    models = [NearestCentroidClassifier(), KNNClassifier(5)]
    header, rows = load_csv("day05/iris.csv")
    train, test = train_test_split(rows)

    train_sets = [train, train * 10, train * 100]

    print("model      size        fit       score")
    def time_model(models, train_sets):
        for model in models:
            for train_set in train_sets:
                model, fit_time = measure(model.fit, train_set)
                _, score_time = measure(model.score, test)
                print(f"{model}    {len(train_set)}    {fit_time:.4f}       {score_time:.4f}" )


    time_model(models, train_sets)