/*
 * 48. Rotate Image
 * https://leetcode.com/problems/rotate-image/
 * Submitted in C on LeetCode.
 */

void rotate(int** matrix, int matrixSize, int* matrixColSize) {
    int matrix2[matrixSize][matrixSize];
    for(int i=0;i<matrixSize;i++){
        for(int j=0;j<matrixSize;j++){
            matrix2[i][j]=matrix[i][j];
        }
    }
    for(int k=0;k<matrixSize;k++){
        for(int n=matrixSize-1;n>=0;n--){
            int c=matrixSize-1-n;
            matrix[k][c]=matrix2[n][k];
        }
    }
}
