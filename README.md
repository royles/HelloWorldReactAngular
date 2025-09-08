Download and Install NVM and NodeJ

https://docs.npmjs.com/downloading-and-installing-node-js-and-npm#using-a-node-version-manager-to-install-nodejs-and-npm
# Download and install nvm:
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
# in lieu of restarting the shell
\. "$HOME/.nvm/nvm.sh"
# Download and install Node.js:
nvm install 22
# Verify the Node.js version:
node -v # Should print "v22.17.1".
nvm current # Should print "v22.17.1".
# Verify npm version:
npm -v # Should print "10.9.2".

https://angular.dev/tools/cli/setup-local


npx create-react-app hello-world-react




Install Angular CLI
npm install -g @angular/cli

Create App Template
ng new hello-world-angular
cd hello-world-angular

export PATH=/home/cdsw/.nvm/versions/node/v22.17.1/bin:$PATH

https://leejjon.medium.com/create-a-react-app-served-by-express-js-node-js-and-add-typescript-33705be3ceda
