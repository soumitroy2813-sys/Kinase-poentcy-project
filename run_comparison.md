## Cold-drug

       Model  MSE_ref  MSE_clean  MSE_delta  Pearson_ref  Pearson_clean  Pearson_delta  Spearman_ref  Spearman_clean  Spearman_delta  CI_ref  CI_clean  CI_delta
       Ridge    0.825      0.825      0.000        0.718          0.718          0.000         0.716           0.716           0.000   0.768     0.768     0.000
RandomForest    0.619      0.619      0.000        0.815          0.815          0.000         0.820           0.820           0.000   0.819     0.819     0.000
     XGBoost    0.598      0.598      0.000        0.812          0.812          0.000         0.815           0.815           0.000   0.815     0.815     0.000
         MLP    0.483      0.483      0.000        0.847          0.847          0.000         0.847           0.847           0.000   0.835     0.835     0.000
         CNN    0.673      0.659     -0.014        0.781          0.786          0.005         0.781           0.787           0.006   0.799     0.801     0.002

## Scaffold

       Model  MSE_ref  MSE_clean  MSE_delta  Pearson_ref  Pearson_clean  Pearson_delta  Spearman_ref  Spearman_clean  Spearman_delta  CI_ref  CI_clean  CI_delta
       Ridge    0.961      0.961        0.0        0.673          0.673            0.0         0.665           0.665             0.0   0.742     0.742       0.0
RandomForest    0.744      0.744        0.0        0.771          0.771            0.0         0.775           0.775             0.0   0.789     0.789       0.0
     XGBoost    0.735      0.735        0.0        0.765          0.765            0.0         0.763           0.763             0.0   0.784     0.784       0.0

## Docking

       Drug  Vina_kcal_mol_ref  Vina_kcal_mol_clean  Vina_kcal_mol_delta  Centroid_dist_to_crystal_A_ref  Centroid_dist_to_crystal_A_clean  Centroid_dist_to_crystal_A_delta  Hinge_dist_A_ref  Hinge_dist_A_clean  Hinge_dist_A_delta
  PONATINIB            -10.230              -10.267               -0.037                            3.51                              3.48                             -0.03              5.46                5.45               -0.01
  PAZOPANIB             -9.269               -9.186                0.083                            5.38                              5.51                              0.13              7.79                7.98                0.19
REGORAFENIB             -9.108               -9.110               -0.002                            5.47                              5.35                             -0.12              4.04                3.91               -0.13
   AXITINIB             -8.716               -8.705                0.011                            1.47                              1.48                              0.01              3.89                3.92                0.03
  ERLOTINIB             -7.356               -7.662               -0.306                            2.21                              2.99                              0.78              3.00                4.22                1.22
HYDRALAZINE             -6.591               -6.598               -0.007                            5.61                              5.41                             -0.20              8.31                8.47                0.16

