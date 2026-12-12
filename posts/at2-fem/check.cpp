#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>

// Assemble the tridiagonal matrix for -d'' + d = 0 on [0,6].
int main() {
  std::cout << std::setprecision(14);
  for (int n : {6,12,24,48}) {
    const double h=6.0/n, a=1/h+h/3, b=-1/h+h/6;
    std::vector<double> diag(n+1,2*a), rhs(n+1), d(n+1);
    d[0]=1; d[n]=std::exp(-6.);
    rhs[1]=-b*d[0]; rhs[n-1]=-b*d[n];
    for(int i=2;i<n;i++){
      double m=b/diag[i-1];
      diag[i]-=m*b; rhs[i]-=m*rhs[i-1];
    }
    for(int i=n-1;i>=1;i--)
      d[i]=(rhs[i]-(i==n-1 ? 0 : b*d[i+1]))/diag[i];
    double err=0;
    for(int i=0;i<n;i++)
      for(int j=0;j<2;j++){
        double t=.5+(2*j-1)*std::sqrt(1./12);
        double r=(1-t)*d[i]+t*d[i+1]-std::exp(-(i+t)*h);
        err+=h*r*r/2;
      }
    std::cout<<n<<" "<<d[n/6]<<" "<<std::sqrt(err)<<"\n";
  }
}
