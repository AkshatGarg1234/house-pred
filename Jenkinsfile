pipeline{
	agent any
	stages{
		stage('fetch'){
			steps{
			   git branch:'main',url:'https://github.com/AkshatGarg1234/house-pred.git'
			}	
		}
		stage('build'){
			steps{
				sh 'docker build -t house-price:${BUILD_NUMBER} .'
			}
		}
		stage('run'){
			steps{
				sh 'docker run --rm house-price:${BUILD_NUMBER}'
			}
		}
	}
}
