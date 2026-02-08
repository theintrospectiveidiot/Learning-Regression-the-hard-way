#include<stdio.h>
#include<math.h>
#include<time.h>

void Square_Trick(float* m,float* c,float* z,float* rmse,float y,float eta,float x)
{
*z = *m*(x) + *c;
*m = *m + eta*(y - *z)*x;
*c = *c + eta*(y - *z);
}

int main()
{
float f[5] = {0.202,0.387,0.583,0.776,0.994};
float l1[5] = {500,1000,1500,2000,2500};
float l2[6];
clock_t start,end;
double time;
float m=0,c=0,eta=0.01,rmse=0,z=0;
FILE *g;
FILE *h;
FILE *p;
h = popen("gnuplot -persist","w");
g = popen("gnuplot -persist","w");
int i,j,k;


fprintf(g,"set title 'RMSE vs Iterations'\n");
fprintf(g,"set xlabel 'No. of Iterations'\n");
fprintf(g,"set ylabel 'RMSE'\n");
fprintf(g,"plot '-' with linespoints title 'Error'\n");


fprintf(h,"set title 'Linear Regression'\n");
fprintf(h,"set xlabel 'No. of Rooms'\n");
fprintf(h,"set ylabel 'Predicted Price'\n");
fprintf(h,"set key off\n");
fprintf(h,"plot (%f*x)+%f with line linewidth 4\n",m,c);

start = clock();

for(i=0;i<5;i++)
{for(k=0;k<200;k++){
 for(j=4;j>=0;j--){Square_Trick(&m,&c,&z,&rmse,l1[j],eta,f[j]);
                   rmse += (l1[j]-z)*(l1[j]-z);}
 fprintf(g,"%d %f\n",i,sqrtf(rmse/6));
 rmse = 0;}
 fprintf(h,"replot (%f*x)+%f with line linewidth 4\n",m,c);
}

end = clock();

time = ((double)(end - start))/CLOCKS_PER_SEC;

fprintf(g,"e\n");
pclose(g);
fprintf(h,"e\n");
pclose(h);
printf("m (weight) = %f\tc (bias) = %f\t%f\nPredicted output for x = 4: %f\nTime Taken: %f seconds\n",m,c,sqrtf(rmse/6),(m*4)+c,time);
}
