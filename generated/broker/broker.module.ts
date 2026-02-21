
import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { SharedModule } from 'src/app/shared/shared.module';
import { FormsModule } from '@angular/forms';
import { NgSelectModule } from '@ng-select/ng-select';
import { DatePickerModule } from '@syncfusion/ej2-angular-calendars';
import { NgxSmartModalModule } from 'ngx-smart-modal';

import { BrokerListComponent } from './brokerlist/brokerlist.component';
import { EditBrokerComponent } from './editbroker/editbroker.component';
import { AddBrokerComponent } from './addbroker/addbroker.component';

@NgModule({
    declarations: [
        BrokerListComponent,
        EditBrokerComponent,
        AddBrokerComponent
    ],
    imports: [
        CommonModule,
        FormsModule,
        NgSelectModule,
        DatePickerModule,
        NgxSmartModalModule.forRoot(),
        RouterModule.forChild([
            { path: '', component: BrokerListComponent },
            { path: 'add', component: AddBrokerComponent },
            { path: 'edit', component: EditBrokerComponent }
        ]),
        SharedModule
    ]
})
export class BrokerModule {}
