"""Quick check of which neighbor values get 100% on each dataset."""

from sklearn.preprocessing import StandardScaler
from knn_wrapper import knnWrapperClass

for name in ("iris", "wine"):
    perfect = []
    for k in range(1, 21):
        knnW = knnWrapperClass()
        knnW.import_train_file(name + "_data.csv", name + "_target.csv")
        knnW.import_test_file(name + "_test_data.csv", name + "_test_target.csv")
        knnW.train(k)
        if list(knnW.predict()) == knnW.df_test_target:
            perfect.append(k)
    print(name, "gets 100% at k =", perfect)

# Same check on wine, but with every column scaled to a similar range first
knnW = knnWrapperClass()
knnW.import_train_file("wine_data.csv", "wine_target.csv")
knnW.import_test_file("wine_test_data.csv", "wine_test_target.csv")
scaler = StandardScaler().fit(knnW.df_train)
knnW.df_train = scaler.transform(knnW.df_train)
knnW.df_test = scaler.transform(knnW.df_test)
perfect = []
for k in range(1, 21):
    knnW.train(k)
    if list(knnW.predict()) == knnW.df_test_target:
        perfect.append(k)
print("wine (scaled) gets 100% at k =", perfect)